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

"use client";

import { useEffect, useState } from "react";
import { toast } from "sonner";

import {
  fetchProfile,
  updateProfileAction,
} from "@/app/actions/handson/all/lms/user/actions";
import type { OwnDetails } from "@/app/actions/handson/all/lms/user/types";
import { Avatar, AvatarFallback, AvatarImage } from "@/components/ui/avatar";
import { Button } from "@/components/ui/button";
import {
  Card,
  CardContent,
  CardFooter,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Skeleton } from "@/components/ui/skeleton";

import t from "@/app/lib/i18n";

export default function ProfilePage() {
  const [saved, setSaved] = useState<OwnDetails | null>(null);
  const [form, setForm] = useState<OwnDetails | null>(null);
  const [state, setState] = useState<"loading" | "ready" | "saving" | "failed">("loading");
  const fields = [
    { id: "first_name", label: t("lms.first_name") },
    { id: "last_name", label: t("lms.last_name") },
    { id: "location", label: t("lms.location") },
  ] as const;

  useEffect(() => {
    fetchProfile()
      .catch(() => null)
      .then((details) => {
        setSaved(details);
        setForm(details);
        setState(details ? "ready" : "failed");
      });
  }, []);

  async function save(details: OwnDetails) {
    setState("saving");
    const { first_name, last_name, location } = details;
    const answer = await updateProfileAction({ first_name, last_name, location }).catch(() => null);
    setState("ready");
    if (!answer) {
      toast.error(t("lms.profile_not_saved"));
      return;
    }
    setSaved(answer);
    setForm(answer);
    toast.success(t("lms.profile_saved"));
  }

  return (
    <div className="container max-w-4xl py-10 space-y-8">
      <h1 className="text-3xl font-bold">{t("lms.my_profile")}</h1>
      {state === "loading" && <Skeleton className="h-80 w-full" />}
      {state === "failed" && <p>{t("lms.profile_did_not_load")}</p>}
      {saved && form && (
        <Card>
          <CardHeader className="flex flex-row items-center gap-4">
            <Avatar className="h-20 w-20">
              <AvatarImage src={saved.picture} />
              <AvatarFallback className="text-2xl">{saved.first_name[0]}</AvatarFallback>
            </Avatar>
            <div className="min-w-0">
              <CardTitle className="text-2xl">{`${saved.first_name} ${saved.last_name}`.trim()}</CardTitle>
              <p className="break-all text-muted-foreground">{saved.email}</p>
            </div>
          </CardHeader>
          <form
            onSubmit={(e) => {
              e.preventDefault();
              void save(form);
            }}
          >
            <CardContent className="grid gap-4 sm:grid-cols-2">
              {fields.map(({ id, label }) => (
                <div key={id} className="space-y-2">
                  <Label htmlFor={id}>{label}</Label>
                  <Input
                    id={id}
                    required={id === "first_name"}
                    maxLength={140}
                    value={form[id]}
                    onChange={(e) => setForm({ ...form, [id]: e.target.value })}
                  />
                </div>
              ))}
            </CardContent>
            <CardFooter>
              <Button type="submit" disabled={state === "saving"}>
                {t("lms.save_changes")}
              </Button>
            </CardFooter>
          </form>
        </Card>
      )}
    </div>
  );
}
