import type { Page } from "@playwright/test";

import { test, expect } from "../../fixtures/test";
import {
  PHONE,
  asPersona,
  hold,
  record,
  refuse,
  serve,
} from "../support/agentTeam";
import { screenTexts, sharedTexts, text } from "../support/texts";
import {
  OVERLAP,
  aContract,
  aPage,
  anOverlappingContract,
} from "./contract-approval.data";
import type { WorkContract } from "./contract-approval.data";

const ROUTE = "/agent-team/approvals";
const DESKTOP = { width: 1280, height: 800 };
const LIST = "contracts?state=proposed";
const REVISE = "contracts/c-314/revise";
const REFUSE = "contracts/c-314/refuse";
const OVERLAP_CODE = "DEVOPS-CONTRACT-OVERLAP";
const COMMENT = "The overlap on the export folder";

function label(key: string, values?: Record<string, string>): string {
  return text(
    screenTexts("contractApproval"),
    `agentTeam.contractApproval.${key}`,
    values,
  );
}

async function openAs(
  page: Page,
  persona: "U47" | "U48",
  items?: WorkContract[],
): Promise<void> {
  await asPersona(page, persona);
  await serve(
    page,
    LIST,
    aPage(items ?? [aContract(), anOverlappingContract()]),
  );
  await page.goto(ROUTE);
}

test.describe("S-F25-30 Contract approval", () => {
  test.beforeEach(async ({ page }) => {
    await page.setViewportSize(DESKTOP);
  });

  test("Normal: the waiting contracts and the selected one show criteria, order, checks, evidence and changes", async ({
    page,
  }) => {
    await openAs(page, "U47");
    for (const column of [
      "ticket",
      "title",
      "version",
      "start",
      "roles",
      "flags",
      "costSoFar",
    ]) {
      await expect(
        page.getByRole("columnheader", { name: label(`columns.${column}`) }),
      ).toBeVisible();
    }
    await expect(
      page.getByRole("row", {
        name: /314.*Payslip export file.*a3f9c21.*0\.38 EUR/,
      }),
    ).toBeVisible();
    await expect(
      page.getByRole("row", {
        name: /318.*Stock counts on a phone.*a3f9c21.*0\.52 EUR/,
      }),
    ).toBeVisible();
    await expect(page.getByText("The file is named by period")).toBeVisible();
    await expect(page.getByText("T0").first()).toBeVisible();
    for (const check of ["unit", "lint", "specs", "end-to-end"]) {
      await expect(
        page.getByText(check, { exact: true }).first(),
      ).toBeVisible();
    }
    await expect(page.getByText("checks with exit codes")).toBeVisible();
    await expect(
      page.getByText("the file name criterion now has its check"),
    ).toBeVisible();
    await expect(
      page.getByRole("button", {
        name: label("actions.approveVersion", { version: "2" }),
      }),
    ).toBeEnabled();
    await expect(
      page.getByRole("button", { name: label("actions.askForARevision") }),
    ).toBeVisible();
    await expect(
      page.getByRole("button", { name: label("actions.refuseAndStopTheRun") }),
    ).toBeVisible();
    await expect(
      page.getByRole("link", { name: label("actions.openTheContract") }),
    ).toBeVisible();
  });

  test("Empty: the screen says no contract waits for approval", async ({
    page,
  }) => {
    await openAs(page, "U47", []);
    await expect(page.getByText(label("states.empty"))).toBeVisible();
    await expect(page.getByRole("button", { name: /approve/i })).toHaveCount(0);
  });

  test("Loading: placeholders show until the contracts arrive", async ({
    page,
  }) => {
    await asPersona(page, "U47");
    const release = await hold(page, LIST);
    await page.goto(ROUTE);
    await expect(page.getByRole("heading").first()).toBeVisible();
    await expect(page.getByText("Payslip export file")).toHaveCount(0);
    await release(aPage([aContract()]));
    await expect(page.getByText("Payslip export file")).toBeVisible();
  });

  test("Error: a refused list call shows the D122 pattern", async ({
    page,
  }) => {
    await asPersona(page, "U47");
    await refuse(
      page,
      LIST,
      "DEVOPS-CONTRACT-LIST",
      {},
      { method: "GET", status: 500 },
    );
    await page.goto(ROUTE);
    const alert = page.getByRole("alert");
    await expect(alert).toBeVisible();
    await expect(alert).toContainText(label("states.error"));
  });

  test("Read-only: a contract in a locked state shows its values and offers no action", async ({
    page,
  }) => {
    await openAs(page, "U47", [aContract({ state: "approved" })]);
    await expect(page.getByText("Payslip export file")).toBeVisible();
    await expect(
      page.getByRole("button", { name: label("actions.askForARevision") }),
    ).toBeDisabled();
    await expect(
      page.getByRole("button", { name: label("actions.refuseAndStopTheRun") }),
    ).toBeDisabled();
    await expect(
      page.getByRole("button", {
        name: label("actions.approveVersion", { version: "2" }),
      }),
    ).toBeDisabled();
  });

  test("Offline: a phone that loses the network is told the screen is not available offline", async ({
    page,
  }) => {
    await page.setViewportSize(PHONE);
    await openAs(page, "U47");
    await expect(page.getByRole("heading").first()).toBeVisible();
    await page.context().setOffline(true);
    await expect(page.getByText(/offline/i).first()).toBeVisible();
    await page.context().setOffline(false);
  });

  test("Phone: the screen asks to continue on a larger screen", async ({
    page,
  }) => {
    await page.setViewportSize(PHONE);
    await openAs(page, "U47");
    await expect(page.getByText(/larger screen/i)).toBeVisible();
  });

  test("Acceptance 5: approving a contract with an overlap is refused and shows the file and both roles", async ({
    page,
  }) => {
    await openAs(page, "U47", [anOverlappingContract()]);
    await refuse(
      page,
      "contracts/c-318/approve",
      OVERLAP_CODE,
      {
        file: OVERLAP.path,
        first_role: OVERLAP.roles[0],
        second_role: OVERLAP.roles[1],
      },
      { method: "POST" },
    );
    await page
      .getByRole("button", {
        name: label("actions.approveVersion", { version: "1" }),
      })
      .click();
    const alert = page.getByRole("alert");
    await expect(alert).toBeVisible();
    await expect(alert).toContainText(OVERLAP.path);
    await expect(alert).toContainText(OVERLAP.roles[0]);
    await expect(alert).toContainText(OVERLAP.roles[1]);
  });

  test("Approve posts the version of the shown contract", async ({ page }) => {
    await openAs(page, "U47", [aContract()]);
    const posted = await record(page, "contracts/c-314/approve");
    await page
      .getByRole("button", {
        name: label("actions.approveVersion", { version: "2" }),
      })
      .click();
    await expect.poll(() => posted.length).toBe(1);
    expect(posted[0]).toEqual({ version: 2 });
  });

  test("Ask for a revision posts the comment", async ({ page }) => {
    await openAs(page, "U47", [aContract()]);
    const posted = await record(page, REVISE);
    await page.getByLabel(label("fields.comment")).fill(COMMENT);
    await page
      .getByRole("button", { name: label("actions.askForARevision") })
      .click();
    await expect.poll(() => posted.length).toBe(1);
    expect(posted[0]).toMatchObject({ comment: COMMENT });
  });

  test("Refuse and stop the run posts the comment", async ({ page }) => {
    await openAs(page, "U47", [aContract()]);
    const posted = await record(page, REFUSE);
    await page.getByLabel(label("fields.comment")).fill(COMMENT);
    await page
      .getByRole("button", { name: label("actions.refuseAndStopTheRun") })
      .click();
    await expect.poll(() => posted.length).toBe(1);
    expect(posted[0]).toMatchObject({ comment: COMMENT });
  });

  test("Ask for a revision refuses an empty comment before posting", async ({
    page,
  }) => {
    await openAs(page, "U47", [aContract()]);
    const posted = await record(page, REVISE);
    await page
      .getByRole("button", { name: label("actions.askForARevision") })
      .click();
    await expect(page.getByRole("alert")).toBeVisible();
    expect(posted).toHaveLength(0);
  });

  test("Refuse and stop the run refuses an empty comment before posting", async ({
    page,
  }) => {
    await openAs(page, "U47", [aContract()]);
    const posted = await record(page, REFUSE);
    await page
      .getByRole("button", { name: label("actions.refuseAndStopTheRun") })
      .click();
    await expect(page.getByRole("alert")).toBeVisible();
    expect(posted).toHaveLength(0);
  });

  test("A user who is not a maintainer is not let in", async ({ page }) => {
    await openAs(page, "U48");
    await expect(
      page.getByRole("button", {
        name: label("actions.approveVersion", { version: "2" }),
      }),
    ).toHaveCount(0);
    await expect(
      page.getByText(text(sharedTexts(), "agentTeam.shared.notAllowed.title")),
    ).toBeVisible();
  });
});
