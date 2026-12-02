import type { Locator, Page, Request } from "@playwright/test";
import { test, expect } from "../../fixtures/test";
import {
  PHONE,
  expectState,
  isEnglish,
  listOf,
  problem,
  stubWork,
} from "../../fixtures/work";

// S-F25-L13 Spec check reports: the aggregated list of E-F25-13 Spec check report, route /spec-check-reports, Open > goes to /agent-pull-requests/<pullRequest.id> (S-F25-06).
// API stood in with fixtures/work.ts: GET /v1/spec-check-reports answers {items, total, facets}, paged by 50.

const SCREEN = "s-f25-l13";
const ROUTE = "/spec-check-reports";
const API = "/v1/spec-check-reports";
const MENU_ITEM = "Spec check reports";
const PAGE_SIZE = 50;
const TOTAL = 120;
const FACET_FIELD = "state";
const FACET_VALUE = "failed";
const FACET_LABEL = /failed/i;
const COLUMNS = [/Pull request/i, /State/i, /Result/i];
const DISABLED_ACTIONS = [/New/i, /Export/i, /Ask about this list/i, /Chart/i];
const SORTABLE: Array<[string, number]> = [
  ["pullRequest", 0],
  ["state", 1],
  ["result", 5],
];
const OPENS = (id: string): string => `/agent-pull-requests/${id}`;

interface Row {
  id: string;
  state: "run" | "passed" | "failed";
  readOnly: boolean;
  pullRequest: { id: string; number: number; state: string };
  result: "passed" | "back-to-agent";
}

function buildRows(count: number): Row[] {
  return Array.from({ length: count }, (_, index): Row => ({
    id: `rep-${index + 1}`,
    state: (["run", "passed", "failed"] as const)[index % 3]!,
    readOnly: false,
    pullRequest: { id: `pr-${index + 1}`, number: 100 + index, state: "draft" },
    result: index % 3 === 2 ? "back-to-agent" : "passed",
  }));
}

const FACETS = {
  state: { run: 40, passed: 40, failed: 40 },
  pullRequest: { "pr-1": 1 },
  result: { passed: 80, "back-to-agent": 40 },
};

function firstPage(): ReturnType<typeof listOf<Row>> {
  return listOf(buildRows(PAGE_SIZE), FACETS, TOTAL);
}

function searchOf(requests: URL[]): URLSearchParams {
  return requests.at(-1)?.searchParams ?? new URLSearchParams();
}

function watch(page: Page): URL[] {
  const requests: URL[] = [];
  page.on("request", (request: Request) => {
    const url = new URL(request.url());
    if (url.pathname === API) requests.push(url);
  });
  return requests;
}

function rowsOf(page: Page): Locator {
  return page
    .getByTestId(SCREEN)
    .getByRole("row")
    .filter({ has: page.getByTestId("row-open") });
}

async function openFacets(page: Page): Promise<void> {
  if ((page.viewportSize()?.width ?? Number.MAX_SAFE_INTEGER) <= PHONE.width) {
    await page.getByTestId("facet-drawer-button").click();
  }
}

test.describe("S-F25-L13 Spec check reports", () => {
  test("is reached from its menu item", async ({ page }) => {
    await stubWork(page, API, { body: firstPage() });
    await page.goto("/");
    await page.getByRole("link", { name: MENU_ITEM }).first().click();
    await expect(page).toHaveURL(new RegExp(`${ROUTE}$`));
    await expectState(page, SCREEN, "listed");
  });

  test("Loading shows the KPI strip, the facets and the table as placeholders", async ({
    page,
  }) => {
    await stubWork(page, API, { body: firstPage(), delayMs: 1500 });
    await page.goto(ROUTE);
    await expectState(page, SCREEN, "loading");
    await expect(page.getByTestId("placeholder-row").first()).toBeVisible();
    await expect(page.getByTestId("kpi-strip")).toBeVisible();
    await expectState(page, SCREEN, "listed");
    await expect(page.getByTestId("placeholder-row")).toHaveCount(0);
  });

  test("Listed shows the first 50 rows, the KPI count, the facet counts and the chart", async ({
    page,
  }) => {
    const requests = watch(page);
    await stubWork(page, API, { body: firstPage() });
    await page.goto(ROUTE);
    await expectState(page, SCREEN, "listed");
    await expect(rowsOf(page)).toHaveCount(PAGE_SIZE);
    await expect(page.getByTestId("kpi-strip")).toContainText(String(TOTAL));
    await expect(page.getByTestId("list-chart")).toBeVisible();
    await expect(page.getByTestId("result-count")).toHaveAttribute(
      "aria-live",
      "polite",
    );
    await openFacets(page);
    await expect(page.getByTestId("facet-panel")).toContainText(String(TOTAL));
    const first = searchOf(requests);
    expect(first.get("page")).toBe("1");
    expect(first.get("size")).toBe(String(PAGE_SIZE));
    await expect(page.getByTestId("row-select").first()).toBeVisible();
    await expect(page.getByTestId("state-badge").first()).toHaveAttribute(
      "data-state",
      /^run$/,
    );
  });

  test("Listed shows the columns of the page when the language is English", async ({
    page,
  }) => {
    test.skip(!isEnglish(), "column labels are checked in English only");
    await stubWork(page, API, { body: firstPage() });
    await page.goto(ROUTE);
    for (const column of COLUMNS) {
      await expect(
        page.getByRole("columnheader", { name: column }),
      ).toBeVisible();
    }
    await expect(
      page.getByRole("heading", { name: MENU_ITEM, level: 1 }),
    ).toBeVisible();
  });

  test("Filtered sends the facet value, shows its chip and the filtered count", async ({
    page,
  }) => {
    const requests = watch(page);
    await stubWork(page, API, { body: firstPage() });
    await page.goto(ROUTE);
    await expectState(page, SCREEN, "listed");
    await stubWork(page, API, {
      body: listOf(buildRows(7), { [FACET_FIELD]: { [FACET_VALUE]: 7 } }, 7),
    });
    await openFacets(page);
    await page
      .getByTestId("facet-panel")
      .getByRole("checkbox", { name: FACET_LABEL })
      .check();
    await expectState(page, SCREEN, "filtered");
    expect(searchOf(requests).get(FACET_FIELD)).toBe(FACET_VALUE);
    await expect(page.getByTestId("filter-chip")).toHaveCount(1);
    await expect(
      page.getByTestId("filter-chip").getByRole("button"),
    ).toBeVisible();
    await expect(page.getByTestId("result-count")).toContainText("7");
    await expect(page.getByTestId("kpi-strip")).toContainText("7");
  });

  test("No result says Nothing matches these filters and Clear filters restores the list", async ({
    page,
  }) => {
    await stubWork(page, API, { body: firstPage() });
    await page.goto(ROUTE);
    await expectState(page, SCREEN, "listed");
    await stubWork(page, API, {
      body: listOf<Row>([], { [FACET_FIELD]: {} }, 0),
    });
    await openFacets(page);
    await page
      .getByTestId("facet-panel")
      .getByRole("checkbox", { name: FACET_LABEL })
      .check();
    await expectState(page, SCREEN, "no-result");
    if (isEnglish()) {
      await expect(
        page.getByText("Nothing matches these filters"),
      ).toBeVisible();
    }
    await stubWork(page, API, { body: firstPage() });
    await page.getByRole("button", { name: /Clear filters/i }).click();
    await expectState(page, SCREEN, "listed");
    await expect(page.getByTestId("filter-chip")).toHaveCount(0);
  });

  test("Empty shows no row and no bulk bar", async ({ page }) => {
    await stubWork(page, API, { body: listOf<Row>([], {}, 0) });
    await page.goto(ROUTE);
    await expectState(page, SCREEN, "empty");
    await expect(rowsOf(page)).toHaveCount(0);
    await expect(page.getByTestId("bulk-bar")).toHaveCount(0);
  });

  test("Selected shows the bulk bar with Tag and Delete disabled", async ({
    page,
  }) => {
    await stubWork(page, API, { body: firstPage() });
    await page.goto(ROUTE);
    await expectState(page, SCREEN, "listed");
    await expect(page.getByTestId("bulk-bar")).toHaveCount(0);
    await page.getByTestId("row-select").first().check();
    await expectState(page, SCREEN, "selected");
    const bar = page.getByTestId("bulk-bar");
    await expect(bar).toBeVisible();
    if (isEnglish()) {
      await expect(bar.getByRole("button", { name: /Tag/i })).toBeDisabled();
      await expect(bar.getByRole("button", { name: /Delete/i })).toBeDisabled();
    }
    await page.getByTestId("row-select").first().uncheck();
    await expectState(page, SCREEN, "listed");
  });

  test("Error is retried once, then shows the alert, and Retry loads the list", async ({
    page,
  }) => {
    const requests = watch(page);
    await stubWork(page, API, { body: firstPage(), failTimes: 2 });
    await page.goto(ROUTE);
    await expectState(page, SCREEN, "error");
    expect(requests.length).toBe(2);
    const alert = page.getByRole("alert");
    await expect(alert).toBeVisible();
    await alert.getByRole("button").click();
    await expectState(page, SCREEN, "listed");
    await expect(rowsOf(page)).toHaveCount(PAGE_SIZE);
  });

  test("Error shows the alert for a problem of the API", async ({ page }) => {
    await stubWork(page, API, {
      status: 500,
      body: problem(500, "DEVOPS-LIST-01"),
    });
    await page.goto(ROUTE);
    await expectState(page, SCREEN, "error");
    await expect(page.getByRole("alert")).toBeVisible();
  });

  test("Recently changed sends view=recent", async ({ page }) => {
    test.skip(!isEnglish(), "view labels are checked in English only");
    const requests = watch(page);
    await stubWork(page, API, { body: firstPage() });
    await page.goto(ROUTE);
    await expectState(page, SCREEN, "listed");
    await page.getByRole("button", { name: /^View/i }).click();
    await page.getByRole("menuitem", { name: /Recently changed/i }).click();
    await expect.poll(() => searchOf(requests).get("view")).toBe("recent");
  });

  for (const [field, position] of SORTABLE) {
    test(`a click on the ${field} header sends sort=${field}, then sort=-${field}`, async ({
      page,
    }) => {
      const requests = watch(page);
      await stubWork(page, API, { body: firstPage() });
      await page.goto(ROUTE);
      await expectState(page, SCREEN, "listed");
      const header = page
        .getByRole("columnheader")
        .filter({ has: page.getByRole("button") })
        .nth(position);
      await header.getByRole("button").click();
      await expect.poll(() => searchOf(requests).get("sort")).toBe(field);
      await header.getByRole("button").click();
      await expect.poll(() => searchOf(requests).get("sort")).toBe(`-${field}`);
    });
  }

  test("Open > goes to /agent-pull-requests/<pullRequest.id> (S-F25-06)", async ({
    page,
  }) => {
    await stubWork(page, API, { body: firstPage() });
    await page.goto(ROUTE);
    await expectState(page, SCREEN, "listed");
    const link = rowsOf(page).first().getByTestId("row-open");
    await expect(link).toHaveAttribute("href", OPENS("pr-1"));
    await link.click();
    await expect(page).toHaveURL(new RegExp(`${OPENS("pr-1")}$`));
  });

  test("the actions with no endpoint in P1 are shown and disabled", async ({
    page,
  }) => {
    test.skip(!isEnglish(), "action labels are checked in English only");
    await stubWork(page, API, { body: firstPage() });
    await page.goto(ROUTE);
    await expectState(page, SCREEN, "listed");
    for (const name of DISABLED_ACTIONS) {
      await expect(
        page.getByTestId(SCREEN).getByRole("button", { name }).first(),
      ).toBeDisabled();
    }
    await expect(
      page.getByPlaceholder(/Describe what you want to see/i),
    ).toBeDisabled();
  });

  test.describe("on a phone", () => {
    test.use({ viewport: PHONE });

    test("Listed keeps the KPI strip, opens the facets in a drawer and scrolls the table sideways", async ({
      page,
    }) => {
      await stubWork(page, API, { body: firstPage() });
      await page.goto(ROUTE);
      await expectState(page, SCREEN, "listed");
      await expect(page.getByTestId("kpi-strip")).toBeVisible();
      await expect(page.getByTestId("facet-panel")).toBeHidden();
      await page.getByTestId("facet-drawer-button").click();
      await expect(page.getByTestId("facet-panel")).toBeVisible();
      await page.keyboard.press("Escape");
      await expect(page.getByTestId("facet-panel")).toBeHidden();
      await expect(page.getByTestId("facet-drawer-button")).toBeFocused();
      const scroller = page
        .getByTestId(SCREEN)
        .getByRole("table")
        .locator("xpath=..");
      await expect
        .poll(() =>
          scroller.evaluate(
            (element) => element.scrollWidth > element.clientWidth,
          ),
        )
        .toBe(true);
    });
  });
});
