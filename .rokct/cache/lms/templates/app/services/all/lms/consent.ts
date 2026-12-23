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

import { platformCall } from "@/app/services/base/platform-gateway";
import type {
  AcceptInput,
  LinkedLearner,
  Relationship,
} from "@/app/actions/handson/all/lms/consent/types";
import type { PartnerStatus, TermsStatus } from "./consent-rules";
import { gatewayAnswer } from "./gateway-answer";

/**
 * A parent's or guardian's yes for a pupil under 18 (queue item 663), over
 * the same commands the app uses. The pupil asks (partner_invite: the server
 * emails the parent six numbers) and the parent answers
 * (partner_accept_invite), which links the two and keeps the acceptance.
 */
export class ConsentService {
  static terms() {
    return platformCall<TermsStatus>("api.user.my_terms_status");
  }

  static partner() {
    return platformCall<PartnerStatus>("api.lms.partner_my_status");
  }

  /** Keeps the birth date of an account that has none, with the acceptance it is asked beside. */
  static birthDate(birth_date: string) {
    return platformCall<TermsStatus>("api.user.accept_terms", { birth_date });
  }

  /**
   * Emails the parent. The server's answer also holds the six numbers; they
   * stop here, because only the parent may have them on this website.
   */
  static async ask(contact: string, relationship: Relationship): Promise<boolean> {
    const sent = await platformCall("api.lms.partner_invite", {
      contact,
      channel: "email",
      relationship,
    });
    return sent !== null;
  }

  /** The parent's side: no session, the code and the parent's own password prove it. */
  static accept(input: AcceptInput) {
    return gatewayAnswer("api.lms.partner_accept_invite", {
      token: input.code,
      email: input.email,
      password: input.password,
      first_name: input.first_name,
      last_name: input.last_name,
    });
  }

  /** The pupils linked to the signed-in parent; the server refuses the call while there are none. */
  static async learners(): Promise<LinkedLearner[]> {
    const res = await platformCall<{ students?: LinkedLearner[] }>("api.lms.partner_my_students");
    return res?.students ?? [];
  }

  static async takeBack(student: string): Promise<boolean> {
    return (await platformCall("api.lms.partner_unlink_student", { student })) !== null;
  }
}
