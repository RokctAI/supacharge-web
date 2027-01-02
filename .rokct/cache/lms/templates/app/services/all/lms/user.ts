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

import { BaseService } from "@/app/services/common/base";
import { getCurrentSession } from "@/app/(auth)/actions";
import {
  OwnDetails,
  OwnDetailsInput,
  UserProfile,
  UserStreak,
} from "@/app/actions/handson/all/lms/user/types";

export class UserService extends BaseService {
  /**
   * Get details of the currently logged-in user.
   */
  static async getUserInfo(): Promise<UserProfile | null> {
    try {
      // The base session user: Frappe's user id is the email the session
      // signed in with. No LMS-specific profile call exists in rlms.
      const session = await getCurrentSession();
      const user = session?.user as
        | { email?: string | null; name?: string | null; image?: string | null }
        | undefined;
      if (!user?.email) return null;
      return {
        name: user.email,
        email: user.email,
        username: user.email,
        full_name: user.name ?? user.email,
        user_image: user.image ?? undefined,
      };
    } catch (error) {
      console.error("UserService.getUserInfo error:", error);
      return null;
    }
  }

  /**
   * Get user streak info.
   */
  static async getStreakInfo(): Promise<UserStreak | null> {
    try {
      // api.lms.my_streak answers { current_streak, best_streak }.
      const data = await this.call<{
        current_streak?: number;
        best_streak?: number;
      }>("api.lms.my_streak");
      if (!data || typeof data !== "object") return null;
      return {
        current_streak: data.current_streak ?? 0,
        longest_streak: data.best_streak ?? 0,
      };
    } catch (error) {
      console.error("UserService.getStreakInfo error:", error);
      return null;
    }
  }

  /** The person's own details. */
  static async getProfile(): Promise<OwnDetails | null> {
    return detailsOf(await this.call("api.user.get_user_profile"));
  }

  /** Saves the person's own details, and answers them as the server keeps them. */
  static async updateProfile(details: OwnDetailsInput): Promise<OwnDetails | null> {
    return detailsOf(
      await this.call("api.user.update_user_profile", { profile_data: details }),
    );
  }
}

function detailsOf(answer: unknown): OwnDetails | null {
  const row = (answer as { data?: Record<string, string | null> } | null)?.data;
  if (!row?.email) return null;
  return {
    email: row.email,
    first_name: row.firstname ?? "",
    last_name: row.lastname ?? "",
    location: row.location ?? "",
    picture: row.img ?? undefined,
  };
}
