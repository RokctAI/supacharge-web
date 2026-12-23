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
import assert from 'node:assert/strict';
import { it } from 'node:test';

import { acceptWords, learnerState, sameEmail, sixDigits } from './consent-rules.ts';

const adult = { accepted: true, full_name_reason: 'self_adult', has_birth_date: true };
const minor = { accepted: true, full_name_reason: null, has_birth_date: true };

it('a pupil of 18 or older opens lessons', () => {
  assert.equal(learnerState('user', adult, { has_partner: false }), 'open');
});

it('a pupil under 18 waits for a parent, and gets in once one is linked', () => {
  assert.equal(learnerState('user', minor, { has_partner: false }), 'needs_parent');
  assert.equal(learnerState('user', { ...minor, full_name_reason: 'partner_granted' }, { has_partner: true }), 'open');
});

it('a yes that was taken back closes the lessons again', () => {
  assert.equal(learnerState('user', { ...minor, full_name_reason: 'partner_granted' }, { has_partner: false }), 'needs_parent');
});

it('no date of birth is asked for, never guessed', () => {
  assert.equal(learnerState('user', { accepted: false, has_birth_date: false }, { has_partner: false }), 'needs_birth_date');
});

it('nothing opens when the server does not answer', () => {
  assert.equal(learnerState('user', null, null), 'unknown');
  assert.equal(learnerState('user', adult, null), 'unknown');
  assert.equal(learnerState(undefined, null, { has_partner: false }), 'unknown');
});

it('a parent has a page of their own, and staff are not asked for a parent', () => {
  assert.equal(learnerState('partner', null, null), 'parent');
  assert.equal(learnerState('System Manager', null, null), 'open');
});

it('a parent reads what went wrong in plain words', () => {
  for (const [server, words] of [
    ['Wrong password for the existing partner account.', /already have a parent account/],
    ['This pairing code is invalid, expired, or already used.', /six numbers don't work/],
    ['That student already has an accountability partner.', /already said yes/],
    ['An account with this email already exists.', /another account/],
    ['Too many wrong codes. Try again in a few minutes.', /ten minutes/],
    ['Traceback: something internal', /our side/],
    [null, /our side/],
  ] as [string | null, RegExp][]) assert.match(acceptWords(server), words);
});

it('six numbers are read however they are typed', () => {
  for (const typed of ['123456', ' 123 456 ', '123-456']) assert.equal(sixDigits(typed), '123456');
  for (const typed of ['', '12345', '1234567', 'abcdef']) assert.equal(sixDigits(typed), null);
});

it('a pupil cannot name their own address as the parent', () => {
  assert.equal(sameEmail('Neo@Example.invalid ', 'neo@example.invalid'), true);
  assert.equal(sameEmail('mum@example.invalid', 'neo@example.invalid'), false);
  assert.equal(sameEmail('', ''), false);
});
