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

import { lastPaidDay, planCard, readableDay, type PlanStatus } from './plan-rules.ts';

const plan: PlanStatus = {
  state: 'active',
  partner_first_name: null,
  renewal_date: '2027-03-01',
  cancelled: false,
  renews: true,
  plan_title: 'Standard',
};

it('a plan that goes on can be cancelled, and a cancelled one carried on', () => {
  assert.equal(planCard(plan, false), 'renews');
  assert.equal(planCard({ ...plan, cancelled: true }, false), 'cancelled');
});

it('a pupil whose parent pays is told so, and the parent has the button', () => {
  const paid = { ...plan, partner_first_name: 'Nomsa' };
  assert.equal(planCard(paid, false), 'somebody-pays');
  assert.equal(planCard(paid, true), 'renews');
});

it('a plan that is over offers nothing to cancel', () => {
  assert.equal(planCard({ ...plan, state: 'renew' }, false), 'ended');
  assert.equal(planCard({ ...plan, renews: false }, false), 'runs-out');
  assert.equal(planCard({ ...plan, renewal_date: null }, false), 'none');
  assert.equal(planCard(null, false), 'none');
});

it('the last paid day is the day before the next month starts', () => {
  assert.equal(lastPaidDay('2027-03-01'), '2027-02-28');
  assert.equal(lastPaidDay('2027-01-01'), '2026-12-31');
  assert.equal(readableDay('2027-02-28', 'en'), '28 February 2027');
});
