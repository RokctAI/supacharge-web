/*
 * Copyright (c) 2026 ROKCT INTELLIGENCE (PTY) LTD
 *
 * This program is free software: you can redistribute it and/or modify
 * it under the terms of the GNU Affero General Public License as published
 * by the Free Software Foundation, version 3.
 *
 * This program is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
 * GNU Affero General Public License for more details.
 *
 * You should have received a copy of the GNU Affero General Public License
 * along with this program. If not, see <https://www.gnu.org/licenses/>.
 */
// Signing up on a website, end to end over the real app/(auth)/actions.ts,
// auth.ts and register-provision-default.ts. The platform's answers are
// shaped as core's pulsar/user_api_v16.py gives them: most refusals are
// HTTP 200 with a `status_code` in the body. Every name here is invented.

import assert from 'node:assert/strict';
import { beforeEach, describe, it } from 'node:test';

process.env.ROKCT_BASE_URL = 'https://school.example.invalid';

const { login, register, verifyRegistrationEmail } = await import('./actions.ts');
const { registerRefusal, resolveRegisterBaseUrl } = await import('./register-provision-default.ts');

const g = globalThis as any;
const EMAIL = 'neo@example.invalid';
const PASSWORD = 'right-password';
let accounts: Record<string, { password: string; confirmed: boolean }>;

const form = (fields: Record<string, string>) => {
  const data = new FormData();
  for (const [k, v] of Object.entries(fields)) data.append(k, v);
  return data;
};
const newAccount = (more: Record<string, string> = {}) =>
  register({ status: 'idle' }, form({ first_name: 'Neo', last_name: 'M', email: EMAIL, password: PASSWORD, ...more }));
const signInAt = (more: Record<string, string> = {}) =>
  login({ status: 'idle' }, form({ email: EMAIL, password: PASSWORD, ...more }));
const asked = () => g.__calls.map((c: any) => c.cmd);

beforeEach(() => {
  process.env.ROKCT_TENANT_LINK = 'single-tenant';
  delete process.env.ROKCT_CONTROL_URL;
  accounts = {};
  g.__calls = [];
  g.__signedIn = undefined;
  g.__requestHeaders = {};
  g.__replies = {
    'api.user.register_user': ({ email, password }: any) => {
      if (accounts[email]) return { message: 'Email address already registered.', status_code: 409 };
      accounts[email] = { password, confirmed: false };
      return { data: { user: { id: email } }, message: 'User registered successfully. Please check your email.', status_code: 200 };
    },
    'api.user.login': ({ usr, pwd }: any) => {
      const account = accounts[usr];
      if (!account || account.password !== pwd) return { message: 'Invalid login credentials', status_code: 401 };
      if (!account.confirmed) {
        return { data: { verification_required: true, email: usr, phone: null }, message: 'Account not verified.', status_code: 403 };
      }
      return { message: 'Logged In', status_code: 200,
        data: { access_token: 'key1:secret1', user: { email: usr, firstname: 'Neo', role: 'user' } } };
    },
    'api.user.verify_email_code': ({ email, otp }: any) => {
      if (otp !== '123456') return { message: 'Invalid or expired verification code.', status_code: 401 };
      accounts[email].confirmed = true;
      return { data: {}, message: 'Email verified successfully.', status_code: 200 };
    },
    'tenant.api.get_subscription_details': () => ({ plan: 'Free', status: 'Active' }),
    'api.system.my_sdks': () => ({ sdks: '*' }),
  };
});

describe('where a new account is made', () => {
  it('at the one business of a single-business site', async () => {
    assert.deepEqual(await resolveRegisterBaseUrl(null), { baseUrl: 'https://school.example.invalid' });
  });

  it('never at the control site', async () => {
    for (const link of ['', 'database', 'one-site']) {
      process.env.ROKCT_TENANT_LINK = link;
      assert.deepEqual(await resolveRegisterBaseUrl(null), { baseUrl: null, error: 'Registration is not offered here.' });
      assert.equal((await newAccount()).status, 'failed');
    }
    assert.deepEqual(g.__calls, []);
  });
});

describe('making an account', () => {
  it('asks for the emailed code, then signs in', async () => {
    const made = await newAccount();
    assert.equal(made.status, 'verify_email');
    assert.equal(g.__signedIn, undefined);
    const wrong = await verifyRegistrationEmail({ email: EMAIL, password: PASSWORD, code: '000000', siteName: null });
    assert.equal(wrong.status, 'failed');
    const right = await verifyRegistrationEmail({ email: EMAIL, password: PASSWORD, code: '123456', siteName: null });
    assert.equal(right.status, 'success');
    assert.equal(g.__signedIn.email, EMAIL);
    assert.deepEqual(g.__signedIn.roles, ['user']);
  });

  it('goes on by itself when no code is needed', async () => {
    g.__replies['api.user.register_user'] = ({ email, password }: any) => {
      accounts[email] = { password, confirmed: true };
      return { data: {}, message: 'User registered successfully.', status_code: 200 };
    };
    const made = await newAccount();
    assert.deepEqual([made.status, made.signedIn, g.__signedIn.email], ['success', true, EMAIL]);
  });

  it('says so when the email is already used, and goes no further', async () => {
    await newAccount();
    g.__calls = [];
    assert.equal((await newAccount({ password: 'somebody-elses' })).status, 'user_exists');
    assert.deepEqual(asked(), ['api.user.register_user']);
  });

  it('says so when sign-up is switched off', async () => {
    g.__replies['api.user.register_user'] = () => ({ message: 'Sign Up is disabled', status_code: 403 });
    assert.deepEqual(await newAccount(), { status: 'failed', error: 'Sign-up is not open yet.' });
  });

  it('shows the server\'s own line for anything else', () => {
    assert.deepEqual(registerRefusal({ message: 'Birth date cannot be in the future.', status_code: 400 }),
      { status: 'failed', error: 'Birth date cannot be in the future.' });
    assert.equal(registerRefusal({ status: false, message: 'User is already registered' })?.status, 'user_exists');
    assert.equal(registerRefusal(null)?.status, 'failed');
    assert.equal(registerRefusal({ message: 'User registered successfully.', status_code: 200 }), null);
  });
});

describe('a sign-up left half done', () => {
  it('is finished at the login: a right password asks for the code', async () => {
    await newAccount();
    assert.deepEqual(await signInAt({ email_code_step: '1' }), { status: 'verify_email', siteName: null });
    await verifyRegistrationEmail({ email: EMAIL, password: PASSWORD, code: '123456', siteName: null });
    assert.equal((await signInAt()).status, 'success');
  });

  it('a wrong password learns nothing about it', async () => {
    await newAccount();
    assert.deepEqual(await signInAt({ password: 'a-guess', email_code_step: '1' }), { status: 'failed', error: 'Invalid credentials.' });
  });

  it('a sign-in page without the code step says why', async () => {
    await newAccount();
    const state = await signInAt();
    assert.equal(state.status, 'failed');
    assert.match(state.error ?? '', /still needs the code/);
  });
});
