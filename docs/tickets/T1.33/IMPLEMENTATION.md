# T1.33: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- Only a maintainer sees Approve, the rights screen is the hosting engineer's and the quality screen the maintainer's (acceptance criteria 2 and 3 of [TICKET.md](TICKET.md)).
- Every screen shows its states: normal, empty, loading, error, read-only and offline (criterion 11), which the shared [`WorkScreenFrame`](../../../frontend/devops/src/work/WorkScreenFrame.vue) already draws.
- A front-end ticket has a Playwright test for each screen (TKT-21, criterion 1).
- The shared frame and the role guard [`requireRole.ts`](../../../frontend/devops/src/router/requireRole.ts) already exist, and the new code fits them.

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | Reload the rights when the repository changes | Remount the frame with `:key` | A reload method or watcher in the frame | The repository input loses focus |
| [D2](#d2) | Where the rights editor keeps its state | Presentational editor, state in the view | The editor calls the client | The view keeps several refs |
| [D3](#d3) | How rights are saved | One change after the other | `Promise.all` | A slower save |
| [D4](#d4) | State of each right | Two maps, `granted` and `saved` | Edit the rights array in place | Missing rights read as false |
| [D5](#d5) | Place of the new routes | Appended at the end | Before the work routes | None, no path overlaps |
| [D6](#d6) | Menu labels | The route's title key | A separate `nav.*` key | Review route has no menu item |
| [D7](#d7) | Where the README puts governance | Own section and subsection | Fold into the work screens section | A longer README |
| [D8](#d8) | How the README shows the endpoints | One flowchart with linked steps | A sequence diagram per screen | Less precise per screen |
| [D9](#d9) | README structure tree | New folders, one comment each | Prose only | Files are not listed |
| [D10](#d10) | Offline wait in the quality e2e | Wait for the read-only state | Wait for the figure, or a timeout | None |
| [D11](#d11) | README names of locale folders and views | Name the three folders and each `*View.vue` | Keep the old wording | A longer diagram label |

## <a id="d1"></a>D1: Reload the rights when the repository changes

**Chosen:** remount `WorkScreenFrame` with `:key="repository"` · **Where:** [`AgentRightsView.vue:124`](../../../frontend/devops/src/views/agentRun/AgentRightsView.vue#L124) · **Source:** K13

| Option | For | Against |
| --- | --- | --- |
| ✅ `:key` remount | The shared frame stays untouched | The repository input is remounted and loses focus |
| A reload method or watcher in the frame | Reloads without a remount | Changes a frame that every work screen uses |
| Load the data outside the frame | No remount | The frame's loading and error states would not cover the load |

**Trade-off:** a lost focus after a change, for a frame no other screen has to be retested against.

**Revisit when:** the frame gets a reload for another screen.

## <a id="d2"></a>D2: Where the rights editor keeps its state

**Chosen:** a presentational component with props and events, mounted in both slots · **Where:** [`AgentRightsEditor.vue`](../../../frontend/devops/src/views/agentRun/AgentRightsEditor.vue), [`AgentRightsView.vue:132-145`](../../../frontend/devops/src/views/agentRun/AgentRightsView.vue#L132-L145) · **Source:** K13

| Option | For | Against |
| --- | --- | --- |
| ✅ Presentational editor, state in the view | One component serves the empty and the default state, and it is easy to test | The view keeps several refs |
| The editor calls the client itself | Fewer refs in the view | Not stated by the workers beyond this |
| Duplicate the markup in both slots | No new component | Two copies to keep alike |

**Trade-off:** more refs in the view for one editor.

**Revisit when:** the view grows past what its refs can hold.

## <a id="d3"></a>D3: How rights are saved

**Chosen:** one `change()` per toggled permission, one after the other, reverting only the refused ones · **Where:** [`AgentRightsView.vue:87-110`](../../../frontend/devops/src/views/agentRun/AgentRightsView.vue#L87-L110) · **Source:** K13

| Option | For | Against |
| --- | --- | --- |
| ✅ Sequential | Stable request order, and each row is refused on its own | Slower |
| `Promise.all` | Faster | Order is not stable |

**Trade-off:** a slower save for a stable order.

**Revisit when:** many permissions make the save slow.

## <a id="d4"></a>D4: State of each right

**Chosen:** two maps keyed by `AGENT_PERMISSIONS` · **Where:** [`AgentRightsView.vue:31-32`](../../../frontend/devops/src/views/agentRun/AgentRightsView.vue#L31-L32) · **Source:** K13

| Option | For | Against |
| --- | --- | --- |
| ✅ `granted` and `saved` maps | A missing right reads as false, and a revert is trivial | Two structures to keep in step |
| Edit the `AgentRight` array in place | One structure | A revert needs the old values |

**Trade-off:** two maps for a trivial revert.

**Revisit when:** the service returns rights with more than a grant flag.

## <a id="d5"></a>D5: Place of the new routes

**Chosen:** append the seven routes, `/approvals/review` right after `/approvals` · **Where:** [`routes.ts:205-245`](../../../frontend/devops/src/router/routes.ts#L205-L245) · **Source:** K16

| Option | For | Against |
| --- | --- | --- |
| ✅ Append | Smallest diff, and no catch-all route exists | None found |
| Insert before the work routes | Groups by family | A larger diff, and no path overlaps anyway |

**Trade-off:** none.

**Revisit when:** a catch-all route is added.

## <a id="d6"></a>D6: Menu labels

**Chosen:** six items, `labelKey` equal to the route's `titleKey`, same roles, none for `/approvals/review` · **Where:** [`items.ts:59-64`](../../../frontend/devops/src/navigation/items.ts#L59-L64) · **Source:** K16

| Option | For | Against |
| --- | --- | --- |
| ✅ The title key | One key per screen, no extra catalogue entries | The hosting engineer has no menu way in to the review screen (see follow-ups) |
| A separate `nav.*` key | Menu and title can differ | More catalogue entries |

**Trade-off:** one key per screen.

**Revisit when:** the hosting engineer needs a read-only way in.

## <a id="d7"></a>D7: Where the README puts the governance rules and screens

**Chosen:** a "Governance business logic" section and a "The governance screens" subsection · **Where:** [`README.md:177`](../../../frontend/devops/README.md#L177), [`README.md:286`](../../../frontend/devops/README.md#L286) · **Source:** K17

| Option | For | Against |
| --- | --- | --- |
| ✅ Own section and subsection | Each family is findable, like the existing ones | A longer README |
| Fold into the work screens section | Shorter | Mixes families |
| One section for governance and agent team | Shorter | Mixes families |

**Trade-off:** length for findability.

**Revisit when:** the README is split per family.

## <a id="d8"></a>D8: How the README shows the endpoints

**Chosen:** the endpoints in the steps, with one flowchart like the agent-team one · **Where:** [`README.md:305`](../../../frontend/devops/README.md#L305) · **Source:** K17

| Option | For | Against |
| --- | --- | --- |
| ✅ One flowchart, linked steps | Consistent with the other families, shows guard and client path | Less precise per screen |
| Only list the screens | Shortest | Endpoints left to the source |
| A sequence diagram per screen | More precise | Much longer |

**Trade-off:** precision for consistency.

**Revisit when:** a screen has a flow the flowchart cannot show.

## <a id="d9"></a>D9: README structure tree

**Chosen:** add the seven new folders in alphabetical order, one comment each · **Where:** [`README.md:424`](../../../frontend/devops/README.md#L424) · **Source:** K17

| Option | For | Against |
| --- | --- | --- |
| ✅ Folders in the tree | The tree stays a folder map, as the readme skill asks | Files not listed |
| Prose only | Short | Folders are hard to find |
| List every file | Complete | Files change often |

**Trade-off:** a folder map, not a file list.

**Revisit when:** the folders are renamed.

## <a id="d10"></a>D10: Offline wait in the quality e2e

**Chosen:** wait for the read-only state before going offline · **Where:** [`agent-quality.e2e.ts:181`](../../../frontend/devops/e2e/approval/agent-quality.e2e.ts#L181) · **Source:** K05

| Option | For | Against |
| --- | --- | --- |
| ✅ Wait for read-only | Same pattern as the approvals offline test, deterministic | None found |
| Wait for the figure | Direct | Not chosen, reason not given |
| A timeout | Simple | A time-based wait |

**Trade-off:** none.

**Revisit when:** the frame changes how it shows read-only.

## <a id="d11"></a>D11: README wording for locale folders and views

**Chosen:** name the three locale folders with their `en` and `fr` catalogues, and each view as one `*View.vue` plus `AgentRightsEditor.vue` · **Where:** [`README.md:313-320`](../../../frontend/devops/README.md#L313-L320) · **Source:** K17, round 2 of the review

| Option | For | Against |
| --- | --- | --- |
| ✅ Explicit names | Match the code exactly | A longer diagram label |
| One `locales/approval/` reference | Shorter | Wrong: the catalogues are in three folders |
| Claim composables and types beside each view | The old text | Not in the files |

**Trade-off:** length for accuracy.

**Revisit when:** the folders change.

## 📝 Assumptions behind the choices

- The services behind the screens (T1.09, T1.23, T1.25) are taken as built: supports [D3](#d3) and [D8](#d8).
- `frontend/devops` follows this repository's layout: supports [D5](#d5) and [D9](#d9).
- The terse use-case criteria are written as given (TKT-8): supports [D2](#d2) and [D6](#d6).
