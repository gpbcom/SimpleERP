# T1.44 plan: Transition removed, endpoints, docstrings, typing and the service and repository shape enforced

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [the consequences of D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)
- [Repository layout](../../technical/architecture/repository-layout.md#the-layout)
- [D577](../../specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md)
- [D578](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md)
- [The service and repository layers](../../technical/architecture/service-and-repository-layers.md)
- [D579](../../specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md)
- [The repository layout](../../technical/architecture/repository-layout.md)
- [D580](../../specs/06-decisions/technical/d580-one-folder-per-entity.md)
- [📜 D438 Repository layout](../../specs/06-decisions/technical/d438-repository-layout.md)
- [D388](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md)
<!-- /ticket:specs -->

## Summary

T1.44 planned as 49 tasks over six waves. It keeps the 45 tasks of the plan approved on 2026-12-01 (K01 to K45, same ids) and adds D579 as four tasks. K46 writes the tests of the twelfth new rule, no product file named after its layer or kind. K47 implements that rule. K48 renames the devops files and K49 the files of the open product, both with T1.42's move_modules.py, before K17 removes the layout codemods. Wave 1 is the 13 test-writer tasks (K01 to K12, K46). Wave 2 holds the four conventions scanners, the typed JSON alias, the end of the pending lists in tests/conventions/helpers.py and the two rename tasks. Wave 3 removes the old layout and the codemods (K17), adds the typing scanner (K21) and the file-name scanner (K47). Wave 4 is the sweeps for docstrings, typing and the D578 shape, package by package and harness folder by harness folder, plus the documents rewriter, AGENT.md, CLAUDE.md and the design pages. Wave 5 rewrites the documents of the done tickets, now with the renamed paths, and sweeps the tests. Wave 6 redraws the READMEs. The rename tables and the scanner contracts are fixed in the interfaces. The service and repository scanners now find classes by name inside the service/ and storage/ folders rather than by file name, so they still work after the renames. One owner question has to be settled at approval: three devops pairs become the same name once the suffix is dropped. The plan proposes separate sub-folders for them.

## Assumptions

- The roadmap names no use case, business rule, entity, flow or requirement for this ticket: the acceptance criteria cite D576, D577 and D578 (and D579), which settle the ticket.
- The roadmap row gives docs, .claude, .github, tests, backend/models, backend/shared, backend/devops and backend/platform as the places it changes.
- The row counts twelve new tests in tests/conventions/: three for D576, one for D577, seven for D578, one for D579; the D578 trait order in criteria 12 to 18 follows the row's list.
- The exact set of retired paths the rewrite script handles is the list of tests/layout/test_repository_paths.py from T1.37 to T1.43.
- The ticket depends on T1.40 and T1.43, so the old layout is assumed no longer needed by any open package when it starts.
- The signatures that Python or a third-party base forces are not named by the specifications; the ticket lists them by name in tests/conventions/helpers.py as D577 requires.
- D579's own assumptions are kept as written: the helpers.py list starts with the BugOrFeatureRequest files and erp_testing's StandInRequest, tests/ and qa/ keep their names, and a taken name goes to the owner.
- Criteria 21 to 24 split the D579 deliverables of the roadmap row, as no page numbers them.
- The name of the typed JSON alias of the harness is not specified; it is a class attribute of erp_harness and of erp_ci.
- TICKET.md and PROGRESS.md already existed and were complete, so they were kept unchanged.
- This re-plan keeps the plan approved on 2026-12-01 (K01 to K45, same ids and contracts) and adds the D579 deliverables as K46 (tests of the twelfth rule), K47 (its scanner), K48 (devops renames) and K49 (open product renames). The D578 scanners (K05, K06, K15, K16) and EntityLayerScanner (K12, K19) now find service and repository classes by class name inside the service/ and storage/ folders, or under the D579 file names, never by the old suffixed file names.
- Start rule (TKT-16): this plan has to change files that the open tickets T1.42 and T1.12 hold. For T1.42 these are AGENT.md, tests/conventions/helpers.py, test_layers.py, test_structure.py, the docs/technical design pages and the packages of backend/models, backend/shared and backend/platform. For T1.12 they are the packages of backend/devops. D579 also needs T1.42's move_modules.py, and every product file renamed. The plan cannot work around these files, so the ticket waits until both tickets are done. The tasks list those files by folder.
- T1.43 is a prerequisite whose interface is not known yet (not committed). The plan assumes it leaves erp_entities' BaseService and BaseRepository in the D578 shape, as the approved plan did.
- OWNER QUESTION (D579: 'T1.44 asks the owner rather than choose another name'). Three devops pairs collide in one folder once the suffix is dropped: erp_devops/entities/base_service.py and base_repository.py would both become base.py, and so would tests/entities/sample_service.py and sample_repository.py (sample.py) and test_base_service.py and test_base_repository.py (test_base.py). D579 says no collision exists on develop, which is not true of devops. The plan proposes keeping each name exactly as the rule gives it and splitting by entity type into sub-folders, as AGENT.md's File shape does: erp_devops/entities/services/base.py, erp_devops/entities/repositories/base.py, tests/entities/services/{test_base,sample}.py and tests/entities/repositories/{test_base,sample}.py. This also relieves tests/entities/, which is at its limit of five files. If the owner chooses otherwise, the K48 table, the K27 interface and the K44 brief change before approval.
- D579 lists only the BugOrFeatureRequest files and erp_testing's StandInRequest as entity-named. T1.42 moved StandInRequest into erp_models, so ENTITY_NAMED_FILES names it at backend/models/src/erp_models/testing/stand_in/stand_in_request.py with its test at backend/models/tests/testing/stand_in/test_stand_in_request.py.
- devops's own test helper backend/devops/tests/support/stand_in/stand_in_request.py is not in D579's list. Under the conservative reading it is renamed to stand_in.py. The reviewer or the owner may instead add it to ENTITY_NAMED_FILES as a StandInRequest.
- T1.12's audit, rights and runs files of backend/devops are renamed by the same rule once that ticket is done, test_read_request.py included. The conservative reading applies: every suffixed file is renamed unless it is listed.
- The rename tables of K48 and K49 are fixed in their interfaces, so that later tasks know the new paths. move_modules.py may change a file outside the folders of the renaming task. That change is reverted and reported, and the task owning that folder applies the table (K17, K24 to K33, K39, K42).
- pytest's --import-mode=importlib is set only in a package where two test files end up sharing a name after renaming: erp-entities, and erp-country-rules if its models test still exists. devops, platform and erp-context already use it (D579).
- The twelfth test lives in a new folder, tests/conventions/file_names/, as LayerNameScanner with layer_named_files() and listed_paths_missing(). The specifications do not name the module.
- The rename plans are written as docs/tickets/T1.44/tests-evidences/renames-devops.yaml and renames-open.yaml, in move_modules.py's `moves: [{from, to}]` format. K36 folds them into retired-paths.yaml, the `moves:` mapping the documents rewriter reads, so that the done tickets' documents follow the renamed paths too.
- The typed JSON alias of the harness is the class JsonTypes (Value, Object) of erp_harness.models.json_types and erp_ci.models.json_types, as TICKET.md's assumption records. FORCED_ANNOTATIONS lists the forced signatures by function name.
- The back-end architecture and data-model design pages are docs/technical/architecture/backend.md and docs/technical/data/data-model.md. D579 asks for them to follow the renamed files, so K20 takes them.

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08), [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12), [K46](#k46), [K50](#k50), [K52](#k52), [K55](#k55), [K68](#k68) | 8 of 17 |
| 2 | [K13](#k13), [K14](#k14), [K15](#k15), [K16](#k16), [K18](#k18), [K19](#k19), [K48](#k48), [K49](#k49), [K51](#k51), [K53](#k53), [K69](#k69) | 8 of 11 |
| 3 | [K17](#k17), [K21](#k21), [K47](#k47), [K56](#k56) | 4 of 4 |
| 4 | [K20](#k20), [K22](#k22), [K23](#k23), [K24](#k24), [K25](#k25), [K26](#k26), [K27](#k27), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33), [K34](#k34), [K35](#k35), [K37](#k37), [K38](#k38), [K54](#k54), [K60](#k60), [K61](#k61), [K65](#k65), [K66](#k66), [K67](#k67) | 8 of 23 |
| 5 | [K39](#k39), [K40](#k40), [K41](#k41), [K42](#k42), [K62](#k62), [K64](#k64), [K70](#k70), [K71](#k71), [K72](#k72) | 8 of 9 |
| 6 | [K73](#k73) | 1 of 1 |
| 7 | [K57](#k57), [K58](#k58) | 2 of 2 |
| 8 | [K74](#k74), [K59](#k59) | 2 of 2 |
| 9 | [K36](#k36), [K43](#k43), [K44](#k44), [K45](#k45) | 4 of 4 |
| 10 | [K75](#k75) | 1 of 1 |
| 11 | [K63](#k63) | 1 of 1 |
| 12 | [K76](#k76), [K77](#k77), [K78](#k78), [K79](#k79), [K80](#k80), [K81](#k81), [K82](#k82), [K83](#k83) | 8 of 8 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests of the D577 rule: no Any and no object in a type annotation | 🧪 test-writer | none | [K21](#k21) |
| 1 | [K02](#k02) Tests of CI without the old layout | 🧪 test-writer | none | [K24](#k24) |
| 1 | [K03](#k03) Tests of the Google-sections docstring rule of D576 | 🧪 test-writer | none | [K13](#k13) |
| 1 | [K04](#k04) Tests of the endpoint rules of D576 (async endpoints, the \f docstring) | 🧪 test-writer | none | [K14](#k14) |
| 1 | [K05](#k05) Tests of the D578 operation traits (async, get against read, _unsupported and its body) | 🧪 test-writer | none | [K15](#k15) |
| 1 | [K06](#k06) Tests of the D578 wiring traits (logger, injected repositories, Notes, unsupported tests) | 🧪 test-writer | none | [K16](#k16), [K80](#k80) |
| 1 | [K07](#k07) Tests of the harness layout package without the old layout and the codemods | 🧪 test-writer | none | [K17](#k17), [K39](#k39) |
| 1 | [K08](#k08) Tests of harness checks and hooks without the old layout | 🧪 test-writer | none | [K17](#k17), [K39](#k39) |
| 1 | [K09](#k09) Tests of harness tickets, reports and team tools without the old layout | 🧪 test-writer | none | [K17](#k17), [K39](#k39) |
| 1 | [K10](#k10) Tests of the typed JSON aliases of erp_harness and erp_ci | 🧪 test-writer | none | [K18](#k18) |
| 1 | [K11](#k11) Tests of the done tickets' document rewriter and of RepositoryPaths on docs/tickets/ | 🧪 test-writer | none | [K22](#k22), [K39](#k39) |
| 1 | [K12](#k12) Tests of tests/conventions/ without the transition lists | 🧪 test-writer | none | [K19](#k19), [K80](#k80) |
| 1 | [K46](#k46) Tests of the D579 rule: no product file named after its layer or kind | 🧪 test-writer | none | [K48](#k48), [K49](#k49), [K47](#k47) |
| 1 | [K50](#k50) Convention test: the logger is the last constructor argument | 🧪 test-writer | none | [K51](#k51) |
| 1 | [K52](#k52) Convention test: every Internal Helpers method starts with an underscore | 🧪 test-writer | none | [K53](#k53) |
| 1 | [K55](#k55) Tests of D580: one folder per entity, front-end entity folders, one module per purpose | 🧪 test-writer | none | [K56](#k56), [K73](#k73) |
| 1 | [K68](#k68) Tests of the complete Google sections: Args, Returns and Raises | 🧪 test-writer | none | [K69](#k69) |
| 2 | [K13](#k13) DocstringSectionScanner: only Google sections after the summary line | 🐍 implementer | [K03](#k03) | [K23](#k23), [K24](#k24), [K25](#k25), [K26](#k26), [K27](#k27), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33), [K34](#k34), [K35](#k35), [K37](#k37), [K38](#k38), [K54](#k54), [K65](#k65), [K66](#k66), [K67](#k67) |
| 2 | [K14](#k14) EndpointScanner: async endpoints and the \f docstring | 🐍 implementer | [K04](#k04) | [K23](#k23), [K25](#k25), [K26](#k26), [K27](#k27), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33), [K34](#k34), [K35](#k35), [K37](#k37), [K38](#k38), [K54](#k54), [K65](#k65), [K66](#k66), [K67](#k67) |
| 2 | [K15](#k15) EntityOperationScanner: the D578 operation traits | 🐍 implementer | [K05](#k05) | [K20](#k20), [K23](#k23), [K27](#k27), [K35](#k35), [K37](#k37), [K65](#k65), [K66](#k66), [K67](#k67) |
| 2 | [K16](#k16) EntityWiringScanner: the D578 wiring traits | 🐍 implementer | [K06](#k06) | [K20](#k20), [K23](#k23), [K27](#k27), [K35](#k35), [K37](#k37), [K65](#k65), [K66](#k66), [K67](#k67), [K41](#k41), [K83](#k83) |
| 2 | [K18](#k18) The typed JSON alias of erp_harness and erp_ci | 🐍 implementer | [K10](#k10) | [K24](#k24), [K25](#k25), [K26](#k26), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33), [K54](#k54), [K39](#k39), [K42](#k42) |
| 2 | [K19](#k19) Remove the transition lists from tests/conventions/, add the forced and entity-named lists | 🐍 implementer | [K12](#k12) | [K21](#k21), [K47](#k47), [K56](#k56), [K20](#k20), [K23](#k23), [K27](#k27), [K34](#k34), [K35](#k35), [K37](#k37), [K38](#k38), [K65](#k65), [K66](#k66), [K67](#k67), [K42](#k42) |
| 2 | [K48](#k48) Rename the devops files named after their layer (D579), with move_modules.py | 🐍 implementer | [K46](#k46) | [K17](#k17), [K20](#k20), [K27](#k27), [K65](#k65), [K66](#k66), [K67](#k67), [K40](#k40), [K42](#k42), [K57](#k57), [K36](#k36) |
| 2 | [K49](#k49) Rename the open product's files named after their layer (D579), with move_modules.py | 🐍 implementer | [K46](#k46) | [K17](#k17), [K20](#k20), [K34](#k34), [K35](#k35), [K37](#k37), [K38](#k38), [K41](#k41), [K42](#k42), [K58](#k58), [K36](#k36) |
| 2 | [K51](#k51) Logger argument scanner | 🐍 implementer | [K50](#k50) | [K23](#k23), [K27](#k27), [K37](#k37), [K38](#k38), [K65](#k65), [K66](#k66), [K67](#k67), [K83](#k83) |
| 2 | [K53](#k53) InternalHelperScanner | 🐍 implementer | [K52](#k52) | [K23](#k23), [K27](#k27), [K34](#k34), [K37](#k37), [K38](#k38), [K65](#k65), [K66](#k66), [K67](#k67), [K40](#k40), [K41](#k41) |
| 2 | [K69](#k69) DocstringCompletenessScanner: Args, Returns and Raises | 🐍 implementer | [K68](#k68) | [K27](#k27), [K37](#k37), [K65](#k65), [K66](#k66), [K67](#k67), [K62](#k62), [K70](#k70), [K71](#k71), [K72](#k72) |
| 3 | [K17](#k17) Remove the old layout and the layout codemods from the harness | 🐍 implementer | [K07](#k07), [K08](#k08), [K09](#k09), [K48](#k48), [K49](#k49) | [K20](#k20), [K22](#k22), [K39](#k39), [K72](#k72) |
| 3 | [K21](#k21) AnnotationScanner: no Any and no object in a type annotation | 🐍 implementer | [K01](#k01), [K19](#k19) | [K23](#k23), [K24](#k24), [K25](#k25), [K26](#k26), [K27](#k27), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33), [K34](#k34), [K35](#k35), [K37](#k37), [K38](#k38), [K54](#k54), [K65](#k65), [K66](#k66), [K67](#k67), [K39](#k39), [K41](#k41), [K42](#k42) |
| 3 | [K47](#k47) LayerNameScanner: no product file named after its layer or kind | 🐍 implementer | [K46](#k46), [K19](#k19) | [K20](#k20), [K23](#k23), [K42](#k42) |
| 3 | [K56](#k56) The D580 scanners and the folders about no entity | 🐍 implementer | [K55](#k55), [K19](#k19) | [K60](#k60), [K61](#k61), [K62](#k62), [K73](#k73), [K57](#k57), [K58](#k58) |
| 4 | [K20](#k20) Design pages: the service and repository layers, the repository layout, the back end and the data model | 📝 doc-writer | [K19](#k19), [K15](#k15), [K16](#k16), [K17](#k17), [K47](#k47), [K48](#k48), [K49](#k49) | [K63](#k63) |
| 4 | [K22](#k22) The done tickets' document rewriter, and RepositoryPaths on docs/tickets/ | 🐍 implementer | [K11](#k11), [K17](#k17) | [K39](#k39), [K42](#k42), [K72](#k72), [K36](#k36) |
| 4 | [K23](#k23) AGENT.md and CLAUDE.md: docstrings, harness code, typing, the layers, file names, the layout pointer | 📝 doc-writer | [K19](#k19), [K14](#k14), [K13](#k13), [K21](#k21), [K15](#k15), [K16](#k16), [K47](#k47), [K51](#k51), [K53](#k53) | [K62](#k62), [K82](#k82) |
| 4 | [K24](#k24) Remove the old layout from CI's change detection and Bruno collections | 🐍 implementer | [K02](#k02), [K18](#k18), [K13](#k13), [K21](#k21) | [K42](#k42), [K70](#k70), [K71](#k71) |
| 4 | [K25](#k25) CI docstrings and typing: agents, commands, contracts, feature_study, github, pulls, releases, repository | 🐍 implementer | [K18](#k18), [K13](#k13), [K21](#k21), [K14](#k14) | [K70](#k70), [K71](#k71) |
| 4 | [K26](#k26) CI docstrings and typing: runs, spec_checks, specs, triage | 🐍 implementer | [K18](#k18), [K13](#k13), [K21](#k21), [K14](#k14) | [K70](#k70), [K71](#k71) |
| 4 | [K27](#k27) devops api: endpoints, docstrings and typing | 🐍 implementer | [K19](#k19), [K14](#k14), [K13](#k13), [K21](#k21), [K15](#k15), [K16](#k16), [K48](#k48), [K51](#k51), [K53](#k53), [K69](#k69) | [K40](#k40), [K57](#k57), [K44](#k44) |
| 4 | [K28](#k28) Harness docstrings and typing: commands, contracts, markdown, plans, specs, docs | 🐍 implementer | [K18](#k18), [K13](#k13), [K21](#k21), [K14](#k14) | [K72](#k72) |
| 4 | [K29](#k29) Harness docstrings and typing: github, hooks | 🐍 implementer | [K18](#k18), [K13](#k13), [K21](#k21), [K14](#k14) | [K72](#k72) |
| 4 | [K30](#k30) Harness docstrings and typing: repair, team | 🐍 implementer | [K18](#k18), [K13](#k13), [K21](#k21), [K14](#k14) | [K72](#k72) |
| 4 | [K31](#k31) Harness docstrings and typing: reports | 🐍 implementer | [K18](#k18), [K13](#k13), [K21](#k21), [K14](#k14) | [K72](#k72) |
| 4 | [K32](#k32) Harness docstrings and typing: tickets | 🐍 implementer | [K18](#k18), [K13](#k13), [K21](#k21), [K14](#k14) | [K72](#k72) |
| 4 | [K33](#k33) Harness docstrings and typing: verification, checks | 🐍 implementer | [K18](#k18), [K13](#k13), [K21](#k21), [K14](#k14) | [K72](#k72), [K78](#k78) |
| 4 | [K34](#k34) erp_models source: docstrings and typing | 🐍 implementer | [K19](#k19), [K14](#k14), [K13](#k13), [K21](#k21), [K49](#k49), [K53](#k53) | [K41](#k41), [K58](#k58), [K43](#k43) |
| 4 | [K35](#k35) platform source: endpoints, docstrings, typing and the D578 shape | 🐍 implementer | [K19](#k19), [K14](#k14), [K13](#k13), [K21](#k21), [K15](#k15), [K16](#k16), [K49](#k49) | [K41](#k41), [K59](#k59), [K44](#k44) |
| 4 | [K37](#k37) Shared libraries source (config, context, country-rules, entities, lifecycle): docstrings, typing, bases | 🐍 implementer | [K19](#k19), [K14](#k14), [K13](#k13), [K21](#k21), [K15](#k15), [K16](#k16), [K49](#k49), [K51](#k51), [K53](#k53), [K69](#k69) | [K41](#k41), [K59](#k59), [K43](#k43), [K77](#k77) |
| 4 | [K38](#k38) Shared libraries and SDK source (logging, metering, outbox, testing, sdk): docstrings and typing | 🐍 implementer | [K19](#k19), [K14](#k14), [K13](#k13), [K21](#k21), [K49](#k49), [K51](#k51), [K53](#k53) | [K41](#k41), [K59](#k59), [K45](#k45) |
| 4 | [K54](#k54) CI docstrings and typing: agent_fix, bugs, revisions | 🐍 implementer | [K18](#k18), [K13](#k13), [K21](#k21), [K14](#k14) | [K70](#k70), [K71](#k71) |
| 4 | [K60](#k60) frontend/devops: entity folders and one module per purpose (D580) | 🖥️ frontend-implementer | [K56](#k56) | [K64](#k64), [K36](#k36), [K63](#k63) |
| 4 | [K61](#k61) frontend/backoffice: entity folders (D580) | 🖥️ frontend-implementer | [K56](#k56) | [K64](#k64), [K36](#k36), [K63](#k63), [K81](#k81) |
| 4 | [K65](#k65) devops service: docstrings, typing and the D578 shape | 🐍 implementer | [K19](#k19), [K14](#k14), [K13](#k13), [K21](#k21), [K15](#k15), [K16](#k16), [K48](#k48), [K51](#k51), [K53](#k53), [K69](#k69) | [K40](#k40), [K57](#k57), [K44](#k44) |
| 4 | [K66](#k66) devops storage, entities and lifecycle: docstrings, typing and the D578 shape | 🐍 implementer | [K19](#k19), [K14](#k14), [K13](#k13), [K21](#k21), [K15](#k15), [K16](#k16), [K48](#k48), [K51](#k51), [K53](#k53), [K69](#k69) | [K40](#k40), [K57](#k57), [K44](#k44) |
| 4 | [K67](#k67) devops models: docstrings and typing | 🐍 implementer | [K19](#k19), [K14](#k14), [K13](#k13), [K21](#k21), [K15](#k15), [K16](#k16), [K48](#k48), [K51](#k51), [K53](#k53), [K69](#k69) | [K40](#k40), [K57](#k57), [K44](#k44) |
| 5 | [K39](#k39) Typing of the repository's harness tests | 🐍 implementer | [K18](#k18), [K21](#k21), [K17](#k17), [K22](#k22), [K07](#k07), [K08](#k08), [K09](#k09), [K11](#k11) | [K79](#k79) |
| 5 | [K40](#k40) devops tests: typing and the unsupported-operations tests | 🐍 implementer | [K27](#k27), [K48](#k48), [K53](#k53), [K65](#k65), [K66](#k66), [K67](#k67) | [K57](#k57), [K44](#k44) |
| 5 | [K41](#k41) Typing of the open packages' tests, and platform's unsupported-operations tests | 🐍 implementer | [K35](#k35), [K34](#k34), [K37](#k37), [K38](#k38), [K21](#k21), [K16](#k16), [K49](#k49), [K53](#k53) | [K58](#k58), [K59](#k59), [K43](#k43), [K44](#k44), [K45](#k45) |
| 5 | [K42](#k42) Typing of the repository's CI, infra, layout and conventions tests | 🐍 implementer | [K18](#k18), [K21](#k21), [K24](#k24), [K19](#k19), [K22](#k22), [K47](#k47), [K48](#k48), [K49](#k49) | none |
| 5 | [K62](#k62) AGENT.md: one folder per entity and complete docstring sections | 📝 doc-writer | [K23](#k23), [K56](#k56), [K69](#k69) | [K82](#k82) |
| 5 | [K64](#k64) READMEs of the front ends after the D580 moves | 📝 doc-writer | [K60](#k60), [K61](#k61) | none |
| 5 | [K70](#k70) CI docstrings: Args, Returns and Raises (agent_fix to github) | 🐍 implementer | [K69](#k69), [K24](#k24), [K25](#k25), [K26](#k26), [K54](#k54) | none |
| 5 | [K71](#k71) CI docstrings: Args, Returns and Raises (models to triage) | 🐍 implementer | [K69](#k69), [K24](#k24), [K25](#k25), [K26](#k26), [K54](#k54) | none |
| 5 | [K72](#k72) Harness docstrings: Args, Returns and Raises | 🐍 implementer | [K69](#k69), [K17](#k17), [K22](#k22), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33) | [K75](#k75), [K78](#k78), [K79](#k79) |
| 6 | [K73](#k73) Entity-folder scanner: the unsupported-operations tests and the request and response schemas | 🐍 implementer | [K55](#k55), [K56](#k56) | [K57](#k57), [K58](#k58) |
| 7 | [K57](#k57) devops: one folder per entity (D580) | 🐍 implementer | [K27](#k27), [K40](#k40), [K48](#k48), [K56](#k56), [K65](#k65), [K66](#k66), [K67](#k67), [K73](#k73) | [K74](#k74), [K36](#k36), [K44](#k44), [K63](#k63) |
| 8 | [K74](#k74) devops: the last services on BaseService and repositories on the five operations (D578) | 🐍 implementer | [K57](#k57) | [K36](#k36), [K44](#k44), [K63](#k63), [K76](#k76) |
| 7 | [K58](#k58) erp_models: one folder per entity (D580), imports rewritten in every importer | 🐍 implementer | [K34](#k34), [K41](#k41), [K49](#k49), [K56](#k56), [K73](#k73) | [K59](#k59), [K36](#k36), [K43](#k43) |
| 8 | [K59](#k59) platform, shared libraries and SDK: one folder per entity (D580) | 🐍 implementer | [K58](#k58), [K35](#k35), [K37](#k37), [K38](#k38), [K41](#k41) | [K36](#k36), [K43](#k43), [K44](#k44), [K45](#k45), [K63](#k63), [K77](#k77) |
| 9 | [K36](#k36) Rewrite the documents of the done tickets | 🐍 implementer | [K22](#k22), [K48](#k48), [K49](#k49), [K57](#k57), [K58](#k58), [K59](#k59), [K60](#k60), [K61](#k61), [K74](#k74) | [K75](#k75), [K63](#k63) |
| 9 | [K43](#k43) READMEs of erp-models, config, context, country-rules, entities, lifecycle | 📝 doc-writer | [K34](#k34), [K37](#k37), [K41](#k41), [K58](#k58), [K59](#k59) | none |
| 9 | [K44](#k44) READMEs of devops and platform | 📝 doc-writer | [K27](#k27), [K40](#k40), [K35](#k35), [K41](#k41), [K57](#k57), [K59](#k59), [K65](#k65), [K66](#k66), [K67](#k67), [K74](#k74) | [K63](#k63), [K76](#k76), [K80](#k80) |
| 9 | [K45](#k45) READMEs of logging, metering, outbox, testing and the SDK | 📝 doc-writer | [K38](#k38), [K41](#k41), [K59](#k59) | none |
| 10 | [K75](#k75) Dead-path scanner: skip downloaded Terraform providers, keep T1.44's own record of the move | 🐍 implementer | [K36](#k36), [K72](#k72) | [K63](#k63) |
| 11 | [K63](#k63) Design pages after the D580 moves | 📝 doc-writer | [K20](#k20), [K57](#k57), [K59](#k59), [K60](#k60), [K61](#k61), [K74](#k74), [K44](#k44), [K36](#k36), [K75](#k75) | [K82](#k82) |
| 12 | [K76](#k76) Devops exceptions packages export their exceptions, and devops imports sit under their own group | 🐍 implementer | [K44](#k44), [K74](#k74) | none |
| 12 | [K77](#k77) Runnable and AsyncRunnable share a base class | 🐍 implementer | [K37](#k37), [K59](#k59) | none |
| 12 | [K78](#k78) Harness and CI scripts: every import under its own group comment | 🐍 implementer | [K33](#k33), [K72](#k72) | none |
| 12 | [K79](#k79) tests/harness setups follow D576 and the json_types tests no longer clash | 🐍 implementer | [K39](#k39), [K72](#k72) | none |
| 12 | [K80](#k80) Two convention tests follow D580 and D576 | 🐍 implementer | [K12](#k12), [K06](#k06), [K44](#k44) | none |
| 12 | [K81](#k81) Back-office e2e tests read the catalogues where D580 moved them | 🖥️ frontend-implementer | [K61](#k61) | none |
| 12 | [K82](#k82) AGENT.md fits the budget of what every session loads | 📝 doc-writer | [K23](#k23), [K62](#k62), [K63](#k63) | none |
| 12 | [K83](#k83) The logger convention test accepts the D578 bases | 🐍 implementer | [K51](#k51), [K16](#k16) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests of the D577 rule: no Any and no object in a type annotation"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests of CI without the old layout"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests of the Google-sections docstring rule of D576"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests of the endpoint rules of D576 (async endpoints, the \f docstring)"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Tests of the D578 operation traits (async, get against read, _unsupported and its body)"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>Tests of the D578 wiring traits (logger, injected repositories, Notes, unsupported tests)"]:::test_writer
    K07["K07 · 🧪 test-writer<br/>Tests of the harness layout package without the old layout and the codemods"]:::test_writer
    K08["K08 · 🧪 test-writer<br/>Tests of harness checks and hooks without the old layout"]:::test_writer
    K09["K09 · 🧪 test-writer<br/>Tests of harness tickets, reports and team tools without the old layout"]:::test_writer
    K10["K10 · 🧪 test-writer<br/>Tests of the typed JSON aliases of erp_harness and erp_ci"]:::test_writer
    K11["K11 · 🧪 test-writer<br/>Tests of the done tickets' document rewriter and of RepositoryPaths on docs/tickets/"]:::test_writer
    K12["K12 · 🧪 test-writer<br/>Tests of tests/conventions/ without the transition lists"]:::test_writer
    K46["K46 · 🧪 test-writer<br/>Tests of the D579 rule: no product file named after its layer or kind"]:::test_writer
    K50["K50 · 🧪 test-writer<br/>Convention test: the logger is the last constructor argument"]:::test_writer
    K52["K52 · 🧪 test-writer<br/>Convention test: every Internal Helpers method starts with an underscore"]:::test_writer
    K55["K55 · 🧪 test-writer<br/>Tests of D580: one folder per entity, front-end entity folders, one module per purpose"]:::test_writer
    K68["K68 · 🧪 test-writer<br/>Tests of the complete Google sections: Args, Returns and Raises"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K13["K13 · 🐍 implementer<br/>DocstringSectionScanner: only Google sections after the summary line"]:::implementer
    K14["K14 · 🐍 implementer<br/>EndpointScanner: async endpoints and the \f docstring"]:::implementer
    K15["K15 · 🐍 implementer<br/>EntityOperationScanner: the D578 operation traits"]:::implementer
    K16["K16 · 🐍 implementer<br/>EntityWiringScanner: the D578 wiring traits"]:::implementer
    K18["K18 · 🐍 implementer<br/>The typed JSON alias of erp_harness and erp_ci"]:::implementer
    K19["K19 · 🐍 implementer<br/>Remove the transition lists from tests/conventions/, add the forced and entity-named lists"]:::implementer
    K48["K48 · 🐍 implementer<br/>Rename the devops files named after their layer (D579), with move_modules.py"]:::implementer
    K49["K49 · 🐍 implementer<br/>Rename the open product's files named after their layer (D579), with move_modules.py"]:::implementer
    K51["K51 · 🐍 implementer<br/>Logger argument scanner"]:::implementer
    K53["K53 · 🐍 implementer<br/>InternalHelperScanner"]:::implementer
    K69["K69 · 🐍 implementer<br/>DocstringCompletenessScanner: Args, Returns and Raises"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K17["K17 · 🐍 implementer<br/>Remove the old layout and the layout codemods from the harness"]:::implementer
    K21["K21 · 🐍 implementer<br/>AnnotationScanner: no Any and no object in a type annotation"]:::implementer
    K47["K47 · 🐍 implementer<br/>LayerNameScanner: no product file named after its layer or kind"]:::implementer
    K56["K56 · 🐍 implementer<br/>The D580 scanners and the folders about no entity"]:::implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K20["K20 · 📝 doc-writer<br/>Design pages: the service and repository layers, the repository layout, the back end and the data model"]:::doc_writer
    K22["K22 · 🐍 implementer<br/>The done tickets' document rewriter, and RepositoryPaths on docs/tickets/"]:::implementer
    K23["K23 · 📝 doc-writer<br/>AGENT.md and CLAUDE.md: docstrings, harness code, typing, the layers, file names, the layout pointer"]:::doc_writer
    K24["K24 · 🐍 implementer<br/>Remove the old layout from CI's change detection and Bruno collections"]:::implementer
    K25["K25 · 🐍 implementer<br/>CI docstrings and typing: agents, commands, contracts, feature_study, github, pulls, releases, repository"]:::implementer
    K26["K26 · 🐍 implementer<br/>CI docstrings and typing: runs, spec_checks, specs, triage"]:::implementer
    K27["K27 · 🐍 implementer<br/>devops api: endpoints, docstrings and typing"]:::implementer
    K28["K28 · 🐍 implementer<br/>Harness docstrings and typing: commands, contracts, markdown, plans, specs, docs"]:::implementer
    K29["K29 · 🐍 implementer<br/>Harness docstrings and typing: github, hooks"]:::implementer
    K30["K30 · 🐍 implementer<br/>Harness docstrings and typing: repair, team"]:::implementer
    K31["K31 · 🐍 implementer<br/>Harness docstrings and typing: reports"]:::implementer
    K32["K32 · 🐍 implementer<br/>Harness docstrings and typing: tickets"]:::implementer
    K33["K33 · 🐍 implementer<br/>Harness docstrings and typing: verification, checks"]:::implementer
    K34["K34 · 🐍 implementer<br/>erp_models source: docstrings and typing"]:::implementer
    K35["K35 · 🐍 implementer<br/>platform source: endpoints, docstrings, typing and the D578 shape"]:::implementer
    K37["K37 · 🐍 implementer<br/>Shared libraries source (config, context, country-rules, entities, lifecycle): docstrings, typing, bases"]:::implementer
    K38["K38 · 🐍 implementer<br/>Shared libraries and SDK source (logging, metering, outbox, testing, sdk): docstrings and typing"]:::implementer
    K54["K54 · 🐍 implementer<br/>CI docstrings and typing: agent_fix, bugs, revisions"]:::implementer
    K60["K60 · 🖥️ frontend-implementer<br/>frontend/devops: entity folders and one module per purpose (D580)"]:::frontend_implementer
    K61["K61 · 🖥️ frontend-implementer<br/>frontend/backoffice: entity folders (D580)"]:::frontend_implementer
    K65["K65 · 🐍 implementer<br/>devops service: docstrings, typing and the D578 shape"]:::implementer
    K66["K66 · 🐍 implementer<br/>devops storage, entities and lifecycle: docstrings, typing and the D578 shape"]:::implementer
    K67["K67 · 🐍 implementer<br/>devops models: docstrings and typing"]:::implementer
  end
  subgraph W5["Wave 5"]
    direction TB
    K39["K39 · 🐍 implementer<br/>Typing of the repository's harness tests"]:::implementer
    K40["K40 · 🐍 implementer<br/>devops tests: typing and the unsupported-operations tests"]:::implementer
    K41["K41 · 🐍 implementer<br/>Typing of the open packages' tests, and platform's unsupported-operations tests"]:::implementer
    K42["K42 · 🐍 implementer<br/>Typing of the repository's CI, infra, layout and conventions tests"]:::implementer
    K62["K62 · 📝 doc-writer<br/>AGENT.md: one folder per entity and complete docstring sections"]:::doc_writer
    K64["K64 · 📝 doc-writer<br/>READMEs of the front ends after the D580 moves"]:::doc_writer
    K70["K70 · 🐍 implementer<br/>CI docstrings: Args, Returns and Raises (agent_fix to github)"]:::implementer
    K71["K71 · 🐍 implementer<br/>CI docstrings: Args, Returns and Raises (models to triage)"]:::implementer
    K72["K72 · 🐍 implementer<br/>Harness docstrings: Args, Returns and Raises"]:::implementer
  end
  subgraph W6["Wave 6"]
    direction TB
    K73["K73 · 🐍 implementer<br/>Entity-folder scanner: the unsupported-operations tests and the request and response schemas"]:::implementer
  end
  subgraph W7["Wave 7"]
    direction TB
    K57["K57 · 🐍 implementer<br/>devops: one folder per entity (D580)"]:::implementer
    K58["K58 · 🐍 implementer<br/>erp_models: one folder per entity (D580), imports rewritten in every importer"]:::implementer
  end
  subgraph W8["Wave 8"]
    direction TB
    K74["K74 · 🐍 implementer<br/>devops: the last services on BaseService and repositories on the five operations (D578)"]:::implementer
    K59["K59 · 🐍 implementer<br/>platform, shared libraries and SDK: one folder per entity (D580)"]:::implementer
  end
  subgraph W9["Wave 9"]
    direction TB
    K36["K36 · 🐍 implementer<br/>Rewrite the documents of the done tickets"]:::implementer
    K43["K43 · 📝 doc-writer<br/>READMEs of erp-models, config, context, country-rules, entities, lifecycle"]:::doc_writer
    K44["K44 · 📝 doc-writer<br/>READMEs of devops and platform"]:::doc_writer
    K45["K45 · 📝 doc-writer<br/>READMEs of logging, metering, outbox, testing and the SDK"]:::doc_writer
  end
  subgraph W10["Wave 10"]
    direction TB
    K75["K75 · 🐍 implementer<br/>Dead-path scanner: skip downloaded Terraform providers, keep T1.44's own record of the move"]:::implementer
  end
  subgraph W11["Wave 11"]
    direction TB
    K63["K63 · 📝 doc-writer<br/>Design pages after the D580 moves"]:::doc_writer
  end
  subgraph W12["Wave 12"]
    direction TB
    K76["K76 · 🐍 implementer<br/>Devops exceptions packages export their exceptions, and devops imports sit under their own group"]:::implementer
    K77["K77 · 🐍 implementer<br/>Runnable and AsyncRunnable share a base class"]:::implementer
    K78["K78 · 🐍 implementer<br/>Harness and CI scripts: every import under its own group comment"]:::implementer
    K79["K79 · 🐍 implementer<br/>tests/harness setups follow D576 and the json_types tests no longer clash"]:::implementer
    K80["K80 · 🐍 implementer<br/>Two convention tests follow D580 and D576"]:::implementer
    K81["K81 · 🖥️ frontend-implementer<br/>Back-office e2e tests read the catalogues where D580 moved them"]:::frontend_implementer
    K82["K82 · 📝 doc-writer<br/>AGENT.md fits the budget of what every session loads"]:::doc_writer
    K83["K83 · 🐍 implementer<br/>The logger convention test accepts the D578 bases"]:::implementer
  end
  K03 --> K13
  K04 --> K14
  K05 --> K15
  K06 --> K16
  K10 --> K18
  K12 --> K19
  K46 --> K48
  K46 --> K49
  K50 --> K51
  K52 --> K53
  K68 --> K69
  K07 --> K17
  K08 --> K17
  K09 --> K17
  K48 --> K17
  K49 --> K17
  K01 --> K21
  K19 --> K21
  K46 --> K47
  K19 --> K47
  K55 --> K56
  K19 --> K56
  K19 --> K20
  K15 --> K20
  K16 --> K20
  K17 --> K20
  K47 --> K20
  K48 --> K20
  K49 --> K20
  K11 --> K22
  K17 --> K22
  K19 --> K23
  K14 --> K23
  K13 --> K23
  K21 --> K23
  K15 --> K23
  K16 --> K23
  K47 --> K23
  K51 --> K23
  K53 --> K23
  K02 --> K24
  K18 --> K24
  K13 --> K24
  K21 --> K24
  K18 --> K25
  K13 --> K25
  K21 --> K25
  K14 --> K25
  K18 --> K26
  K13 --> K26
  K21 --> K26
  K14 --> K26
  K19 --> K27
  K14 --> K27
  K13 --> K27
  K21 --> K27
  K15 --> K27
  K16 --> K27
  K48 --> K27
  K51 --> K27
  K53 --> K27
  K69 --> K27
  K18 --> K28
  K13 --> K28
  K21 --> K28
  K14 --> K28
  K18 --> K29
  K13 --> K29
  K21 --> K29
  K14 --> K29
  K18 --> K30
  K13 --> K30
  K21 --> K30
  K14 --> K30
  K18 --> K31
  K13 --> K31
  K21 --> K31
  K14 --> K31
  K18 --> K32
  K13 --> K32
  K21 --> K32
  K14 --> K32
  K18 --> K33
  K13 --> K33
  K21 --> K33
  K14 --> K33
  K19 --> K34
  K14 --> K34
  K13 --> K34
  K21 --> K34
  K49 --> K34
  K53 --> K34
  K19 --> K35
  K14 --> K35
  K13 --> K35
  K21 --> K35
  K15 --> K35
  K16 --> K35
  K49 --> K35
  K19 --> K37
  K14 --> K37
  K13 --> K37
  K21 --> K37
  K15 --> K37
  K16 --> K37
  K49 --> K37
  K51 --> K37
  K53 --> K37
  K69 --> K37
  K19 --> K38
  K14 --> K38
  K13 --> K38
  K21 --> K38
  K49 --> K38
  K51 --> K38
  K53 --> K38
  K18 --> K54
  K13 --> K54
  K21 --> K54
  K14 --> K54
  K56 --> K60
  K56 --> K61
  K19 --> K65
  K14 --> K65
  K13 --> K65
  K21 --> K65
  K15 --> K65
  K16 --> K65
  K48 --> K65
  K51 --> K65
  K53 --> K65
  K69 --> K65
  K19 --> K66
  K14 --> K66
  K13 --> K66
  K21 --> K66
  K15 --> K66
  K16 --> K66
  K48 --> K66
  K51 --> K66
  K53 --> K66
  K69 --> K66
  K19 --> K67
  K14 --> K67
  K13 --> K67
  K21 --> K67
  K15 --> K67
  K16 --> K67
  K48 --> K67
  K51 --> K67
  K53 --> K67
  K69 --> K67
  K18 --> K39
  K21 --> K39
  K17 --> K39
  K22 --> K39
  K07 --> K39
  K08 --> K39
  K09 --> K39
  K11 --> K39
  K27 --> K40
  K48 --> K40
  K53 --> K40
  K65 --> K40
  K66 --> K40
  K67 --> K40
  K35 --> K41
  K34 --> K41
  K37 --> K41
  K38 --> K41
  K21 --> K41
  K16 --> K41
  K49 --> K41
  K53 --> K41
  K18 --> K42
  K21 --> K42
  K24 --> K42
  K19 --> K42
  K22 --> K42
  K47 --> K42
  K48 --> K42
  K49 --> K42
  K23 --> K62
  K56 --> K62
  K69 --> K62
  K60 --> K64
  K61 --> K64
  K69 --> K70
  K24 --> K70
  K25 --> K70
  K26 --> K70
  K54 --> K70
  K69 --> K71
  K24 --> K71
  K25 --> K71
  K26 --> K71
  K54 --> K71
  K69 --> K72
  K17 --> K72
  K22 --> K72
  K28 --> K72
  K29 --> K72
  K30 --> K72
  K31 --> K72
  K32 --> K72
  K33 --> K72
  K55 --> K73
  K56 --> K73
  K27 --> K57
  K40 --> K57
  K48 --> K57
  K56 --> K57
  K65 --> K57
  K66 --> K57
  K67 --> K57
  K73 --> K57
  K57 --> K74
  K34 --> K58
  K41 --> K58
  K49 --> K58
  K56 --> K58
  K73 --> K58
  K58 --> K59
  K35 --> K59
  K37 --> K59
  K38 --> K59
  K41 --> K59
  K22 --> K36
  K48 --> K36
  K49 --> K36
  K57 --> K36
  K58 --> K36
  K59 --> K36
  K60 --> K36
  K61 --> K36
  K74 --> K36
  K34 --> K43
  K37 --> K43
  K41 --> K43
  K58 --> K43
  K59 --> K43
  K27 --> K44
  K40 --> K44
  K35 --> K44
  K41 --> K44
  K57 --> K44
  K59 --> K44
  K65 --> K44
  K66 --> K44
  K67 --> K44
  K74 --> K44
  K38 --> K45
  K41 --> K45
  K59 --> K45
  K36 --> K75
  K72 --> K75
  K20 --> K63
  K57 --> K63
  K59 --> K63
  K60 --> K63
  K61 --> K63
  K74 --> K63
  K44 --> K63
  K36 --> K63
  K75 --> K63
  K44 --> K76
  K74 --> K76
  K37 --> K77
  K59 --> K77
  K33 --> K78
  K72 --> K78
  K39 --> K79
  K72 --> K79
  K12 --> K80
  K06 --> K80
  K44 --> K80
  K61 --> K81
  K23 --> K82
  K62 --> K82
  K63 --> K82
  K51 --> K83
  K16 --> K83
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef frontend_implementer fill:#e0f2f1,stroke:#0f766e,color:#053b36
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests of the D577 rule: no Any and no object in a type annotation

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K21](#k21) |

**Files** (only this task may change them in its wave):

- `tests/conventions/typing/test_annotation_scanner.py`
- `tests/conventions/typing/test_annotations.py`

**Done when:** `uv run ruff check tests/conventions/typing` passes; `uv run pytest tests/conventions/typing/test_annotation_scanner.py tests/conventions/typing/test_annotations.py -n 2` fails only because tests.conventions.typing.annotation_scanner does not exist yet.

**Brief:**

Write the tests of the fourth new rule of tests/conventions/ (acceptance criterion 11 of docs/tickets/T1.44/TICKET.md), from D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): Any and object are never written in a type annotation of any Python file of the repository, the harness's included, except in the signatures Python or a third-party base forces, listed by name in tests/conventions/helpers.py. (1) tests/conventions/typing/test_annotation_scanner.py: one TestAnnotationScanner class with fixture trees in tmp_path. Parametrise the breaches: a parameter `x: Any`, a return `-> object`, `Dict[str, object]`, `List[Any]`, `typing.Any`, a `ClassVar[object]`, an annotated variable, an attribute `self.x: object`, a string annotation "Optional[object]", each in a package src, in a package tests folder, in the repository's tests/ and in a harness file (.claude/scripts/erp_harness/..., .github/scripts/erp_ci/...). Cases that must pass: `class X(object)`, `SENTINEL = object()`, `isinstance(v, object)`, and `def __eq__(self, other: object) -> bool` when the scanner is built with forced=frozenset({"__eq__"}). The same function is reported when the scanner is built with forced=frozenset(). Do not depend on the content of FORCED_ANNOTATIONS. (2) tests/conventions/typing/test_annotations.py: a TestAnnotations class asserting AnnotationScanner(ROOT).any_or_object_annotations() == []. The folder tests/conventions/typing/ then holds five Python files, its limit: add no other. Follow AGENT.md, Tests. Your own files hold no Any or object annotation and no | union. Write to the interface of this task.

Interface (the tests and the code meet on it): Module tests/conventions/typing/annotation_scanner.py (no base class):

class AnnotationScanner:
    BANNED: ClassVar[FrozenSet[str]] = frozenset({"Any", "object"})
    def __init__(self, root: Path, forced: Optional[FrozenSet[str]] = None) -> None   # forced defaults to tests.conventions.helpers.FORCED_ANNOTATIONS
    def any_or_object_annotations(self) -> List[str]

- Reports every annotation that names Any or object: bare, dotted (typing.Any, builtins.object), inside a subscript (Dict[str, object]) or inside a string annotation (parsed), on a parameter, a return, or an annotated assignment (module, class, ClassVar, instance attribute, local variable).
- Reads every .py file of the src and tests folders of every package (tests.conventions.helpers.package_folders(root)), of the repository's tests/ (root / "tests"), and every harness file (tests.conventions.harness.harness_files.HarnessFiles(root).all_files()); folders of tests.conventions.helpers.SKIPPED_FOLDERS left out.
- A function whose name is in `forced` may name Any or object in its parameters and return.
- Base classes (`class X(object)`) and values (`object()`, `isinstance(v, object)`) are never reported.
- Returns one text per offender, "&lt;path relative to root>:&lt;line> &lt;annotation text>", sorted; [] when clean. Nothing is raised.

tests.conventions.helpers.FORCED_ANNOTATIONS: FrozenSet[str], the names of the functions whose signature Python or a third-party base class forces to name Any or object (for example "__eq__"), one per line with a comment naming who forces it.

Module tests/conventions/typing/test_annotations.py: class TestAnnotations asserting AnnotationScanner(ROOT).any_or_object_annotations() == [].

### <a id="k02"></a>K02: Tests of CI without the old layout

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K24](#k24) |

**Files** (only this task may change them in its wave):

- `tests/ci/bruno_collection/helpers.py`
- `tests/ci/check_contract/test_check_contract.py`
- `tests/ci/detect_changes/helpers.py`
- `tests/ci/detect_changes/image_names/test_image_names.py`
- `tests/ci/detect_changes/new_layout/test_new_layout.py`
- `tests/ci/detect_changes/repository_layout/helpers.py`
- `tests/ci/detect_changes/repository_layout/test_layout_follows_the_files.py`
- `tests/ci/detect_changes/test_detect_changes.py`
- `tests/ci/feature_study/study_note/helpers.py`
- `tests/ci/gitignore/test_logs_folders.py`
- `tests/ci/models/helpers.py`
- `tests/ci/release/test_automerge.py`
- `tests/ci/specs_feature/helpers.py`
- `tests/ci/specs_feature/test_specs_feature.py`
- `tests/ci/check_contract/conftest.py`

**Done when:** `uv run ruff check tests/ci` passes; `uv run pytest tests/ci/detect_changes tests/ci/bruno_collection -n 2` fails only on the cases of the old layout that erp_ci still reads.

**Brief:**

The CI no longer reads the old layout (acceptance criterion 2 of docs/tickets/T1.44/TICKET.md). D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consequences') says the harness, the CI and the start rule read both layouts until T1.44 removes the support of the old one. In the listed tests of tests/ci/, turn every fixture that builds a service at `backend/services/<service>` (now `backend/<service>`, holding its Dockerfile) into the D576 layout, and drop the cases that prove both layouts are read. In tests/ci/detect_changes/new_layout/test_new_layout.py, add cases proving that a change under the old services folder of `backend/services/x` (now `backend/x`) selects no service, and that the bruno collection command refuses or ignores a service folder of the old layout. A mention in text that is no fixture may stay if the same line states the move. The lines you change hold no Any or object annotation (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md) and no | union. Write to the interface of this task.

Interface (the tests and the code meet on it): .github/scripts/erp_ci/changes/change_discovery.py: its class keeps every public method and signature; it reads only the D576 layout: a service is a folder backend/&lt;name>/ holding a Dockerfile (or the manifest the method reads), models and shared and hidden or _ folders left out; the SERVICES ClassVar (the D438 folder of `backend/services/<service>`, now `backend/<service>`) is removed.
.github/scripts/erp_ci/changes/models/change_selection.py, .github/scripts/erp_ci/changes/commands/detect_changes_command.py: same fields and usage, services named backend/&lt;name> only.
.github/scripts/erp_ci/api/bruno_renderer.py and .github/scripts/erp_ci/api/commands/bruno_collection_command.py: --service backend/&lt;name> only; usage text names backend/&lt;name>.

Also own tests/ci/check_contract/conftest.py (plan change approved by the person, 2026-12-02): its repo fixture writes the openapi.json at backend/services/platform/openapi.json (line 23). Point it at backend/platform/openapi.json, the path test_check_contract.py now uses, and change nothing else in it.

### <a id="k03"></a>K03: Tests of the Google-sections docstring rule of D576

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K13](#k13) |

**Files** (only this task may change them in its wave):

- `tests/conventions/docstrings/test_docstring_section_scanner.py`
- `tests/conventions/docstrings/test_docstring_sections.py`

**Done when:** `uv run ruff check tests/conventions/docstrings` passes; `uv run pytest tests/conventions/docstrings -n 2` fails only because tests.conventions.docstrings.docstring_section_scanner does not exist yet.

**Brief:**

Write the tests of the third new rule of tests/conventions/ (acceptance criterion 10 of docs/tickets/T1.44/TICKET.md), from D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'). In every docstring of backend/, plugins/, sdk/ and the harness (.claude/, .github/scripts/), tests left out, the summary line is followed only by Google sections (Attributes:, Args:, Returns:, Yields:, Raises:, Notes:), and every other detail sits under Notes:. (1) tests/conventions/docstrings/test_docstring_section_scanner.py: one TestDocstringSectionScanner class with fixture trees in tmp_path. Use a package under backend/shared/&lt;lib>/src/&lt;pkg>/ or a service backend/&lt;service>/ with its Dockerfile and pyproject.toml, and harness files under .claude/scripts/erp_harness/ and .github/scripts/erp_ci/ with a root pyproject.toml, as tests/conventions/harness/test_harness_scanner.py writes it. Breaches that must be reported: a paragraph of prose after the summary at the docstring's own indentation, a 'Usage:' or 'Example:' header, and a summary wrapped onto a second line. Cases that must pass: a summary alone; a summary then sections with indented bodies; a module, class, function, method and nested-function docstring; an endpoint docstring (a line \f) whose lines before \f are its OpenAPI description; the same breach in a tests/ folder of a package or in the repository's tests/. (2) tests/conventions/docstrings/test_docstring_sections.py: a TestDocstringSections class asserting DocstringSectionScanner(ROOT).prose_outside_sections() == []. Follow AGENT.md, Tests. No Any or object in an annotation (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md) and no | union. Write to the interface of this task.

Interface (the tests and the code meet on it): Module tests/conventions/docstrings/docstring_section_scanner.py (no base class):

class DocstringSectionScanner:
    GOOGLE_SECTIONS: ClassVar[Tuple[str, ...]] = ("Attributes:", "Args:", "Returns:", "Yields:", "Raises:", "Notes:")
    FORM_FEED: ClassVar[str] = "\f"
    def __init__(self, root: Path) -> None
    def prose_outside_sections(self) -> List[str]

- Reads every module, class, function and method docstring (nested ones included) of the src folders of every package (tests.conventions.helpers.source_folders(root)) and of every harness file (tests.conventions.harness.harness_files.HarnessFiles(root).all_files()); every tests folder is left out.
- The first line is the summary. After it, every non-blank line at the docstring's own indentation must be one of GOOGLE_SECTIONS; lines indented under a header belong to it.
- In a docstring holding a line equal to FORM_FEED once stripped (an endpoint's), the lines before that line are its OpenAPI description and are allowed.
- Returns one text per offending docstring, "&lt;path relative to root>:&lt;line> &lt;name>: &lt;first offending line, stripped, cut to 60 characters>", sorted; [] when clean. Nothing is raised.

Module tests/conventions/docstrings/test_docstring_sections.py: class TestDocstringSections asserting DocstringSectionScanner(ROOT).prose_outside_sections() == [].

### <a id="k04"></a>K04: Tests of the endpoint rules of D576 (async endpoints, the \f docstring)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K14](#k14) |

**Files** (only this task may change them in its wave):

- `tests/conventions/endpoints/test_endpoint_scanner.py`
- `tests/conventions/endpoints/test_endpoints.py`

**Done when:** `uv run ruff check tests/conventions/endpoints` passes; `uv run pytest tests/conventions/endpoints -n 2` fails only because tests.conventions.endpoints.endpoint_scanner does not exist yet.

**Brief:**

Write the tests of the first two new rules of tests/conventions/ (acceptance criteria 8 and 9 of docs/tickets/T1.44/TICKET.md), from D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'). Every endpoint of a service's api/ layer is an async def. Every endpoint's docstring is its OpenAPI description, then a line \f, then its Google sections. No other docstring holds \f. (1) tests/conventions/endpoints/test_endpoint_scanner.py: one TestEndpointScanner class that builds fixture trees in tmp_path. A fixture service is backend/&lt;service>/ with a Dockerfile, a pyproject.toml with [project] name and src/erp_&lt;service>/api/v1/&lt;router>.py. Add a root pyproject.toml when a fixture holds harness files, as tests/conventions/harness/test_harness_scanner.py does. Cover each breach failing and each clean case passing. sync_endpoints reports a sync `def` endpoint decorated with @router.get, and not an async one. endpoint_docstrings_without_form_feed reports an endpoint docstring with no \f line, with prose after the \f line other than Google sections, or with no description before it. form_feeds_outside_endpoints reports a \f in a class, function or module docstring of a src folder or of a harness file (.claude/scripts/erp_harness/...), and not one in a tests/ file. A provider of api/dependencies.py, with no route decorator, is no endpoint. (2) tests/conventions/endpoints/test_endpoints.py: a TestEndpoints class, parametrised over the three rule names, that asserts EndpointScanner(ROOT).&lt;rule>() == [] on the repository. Follow AGENT.md, Tests: one class a file, tests named as sentences, no Any or object in any annotation (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md), no union written with |. Write to the interface of this task.

Interface (the tests and the code meet on it): Module tests/conventions/endpoints/endpoint_scanner.py (no base class):

class EndpointScanner:
    ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({"get", "post", "put", "patch", "delete", "head", "options", "api_route", "websocket"})
    FORM_FEED: ClassVar[str] = "\f"
    GOOGLE_SECTIONS: ClassVar[Tuple[str, ...]] = ("Attributes:", "Args:", "Returns:", "Yields:", "Raises:", "Notes:")
    def __init__(self, root: Path) -> None
    def sync_endpoints(self) -> List[str]
    def endpoint_docstrings_without_form_feed(self) -> List[str]
    def form_feeds_outside_endpoints(self) -> List[str]

- An endpoint is a module-level function of a file under &lt;service>/src/&lt;pkg>/api/ of a service found by tests.conventions.helpers.service_folders(root) (a folder backend/&lt;name>/ holding a Dockerfile), decorated with @&lt;name>.&lt;one of ROUTE_METHODS>(...).
- sync_endpoints: each endpoint written `def`, not `async def`.
- endpoint_docstrings_without_form_feed: each endpoint with no docstring, or whose docstring has no line equal to FORM_FEED once stripped, or no non-blank line before it, or, after it, a non-blank line at the docstring's own indentation that is not one of GOOGLE_SECTIONS (lines indented under a header belong to it).
- form_feeds_outside_endpoints: each module, class, function or method docstring holding FORM_FEED that is not an endpoint's, in the src folders of every package (tests.conventions.helpers.source_folders(root)) and in every harness file (tests.conventions.harness.harness_files.HarnessFiles(root).all_files()); tests folders left out.
- Each method returns one text per offender, "&lt;path relative to root>:&lt;line> &lt;reason>", sorted; [] when clean. Nothing is raised.

Module tests/conventions/endpoints/test_endpoints.py: class TestEndpoints, parametrised over the three method names, asserting EndpointScanner(ROOT).&lt;rule>() == [] (ROOT from tests.conventions.helpers).

### <a id="k05"></a>K05: Tests of the D578 operation traits (async, get against read, _unsupported and its body)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K15](#k15) |

**Files** (only this task may change them in its wave):

- `tests/conventions/entities/operations/test_entity_operation_scanner.py`
- `tests/conventions/entities/operations/test_entity_operations.py`

**Done when:** `uv run ruff check tests/conventions/entities/operations` passes; `uv run pytest tests/conventions/entities/operations -n 2` fails only because tests.conventions.entities.operations.entity_operation_scanner does not exist yet.

**Brief:**

Write the tests of the fifth, sixth and seventh new rules of tests/conventions/ (acceptance criteria 12, 13 and 14 of docs/tickets/T1.44/TICKET.md), from D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md, 'Choice'). The five operations are async. A service has get and a repository has read. The `_unsupported(operation)` helper logs and returns the SEOperationNotSupportedError, and an unsupported operation's body is `raise self._unsupported("<operation>")`. The layout is D576's (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), with the file names of D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md): service/&lt;entity>/&lt;entity>.py holds &lt;Entity>Service and storage/&lt;entity>/&lt;entity>.py holds &lt;Entity>Repository. Write the fixtures with these names, and add one fixture proving that a service class is found by its name and its layer folder whatever its file is called. (1) tests/conventions/entities/operations/test_entity_operation_scanner.py: one TestEntityOperationScanner class. Its fixture services in tmp_path are backend/&lt;service>/Dockerfile, a pyproject.toml with [project] name, src/erp_&lt;service>/service/&lt;entity>/&lt;entity>.py and storage/&lt;entity>/&lt;entity>.py. Its fixture bases are a BaseService or BaseRepository class in backend/shared/&lt;lib>/src/&lt;pkg>/ or in a service's entities/ folder. Cover each breach and its clean twin: a sync `def create` in a service, a sync `def read` in a repository, a sync operation in a base; a service with `read`, a repository with `get`; an `_unsupported` that raises, or returns nothing; an operation that raises SEOperationNotSupportedError directly, one that calls self._unsupported without raise, one with another statement beside the raise, one whose argument is not its own name, and a call of `self._not_supported(...)`. A docstring before the raise is allowed. (2) tests/conventions/entities/operations/test_entity_operations.py: a TestEntityOperations class, parametrised over the four rule names, asserting EntityOperationScanner(ROOT).&lt;rule>() == []. No Any or object in an annotation (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md). Write to the interface of this task.

Interface (the tests and the code meet on it): Module tests/conventions/entities/operations/entity_operation_scanner.py (no base class):

class EntityOperationScanner:
    SERVICE_OPERATIONS: ClassVar[Tuple[str, ...]] = ("create", "get", "update", "delete", "list")
    REPOSITORY_OPERATIONS: ClassVar[Tuple[str, ...]] = ("create", "read", "update", "delete", "list")
    UNSUPPORTED_HELPER: ClassVar[str] = "_unsupported"
    RAISING_HELPER: ClassVar[str] = "_not_supported"
    UNSUPPORTED_ERROR: ClassVar[str] = "SEOperationNotSupportedError"
    def __init__(self, root: Path) -> None
    def sync_operations(self) -> List[str]
    def misnamed_reads(self) -> List[str]
    def raising_unsupported_helpers(self) -> List[str]
    def unsupported_bodies(self) -> List[str]

- Service classes: every module-level class whose name ends in `Service` in a module under src/&lt;pkg>/service/ of every service found by tests.conventions.helpers.service_folders(root) (D579 names the file after its entity: service/&lt;entity>/&lt;entity>.py), and every class named BaseService in a src folder of tests.conventions.helpers.source_folders(root). Repository classes: every module-level class whose name ends in `Repository` in a module under src/&lt;pkg>/storage/ of those services, and every class named BaseRepository. File names are never used to find them.
- sync_operations: an operation of SERVICE_OPERATIONS in a service class, or of REPOSITORY_OPERATIONS in a repository class, written `def`.
- misnamed_reads: a service class with a method `read`, a repository class with a method `get`.
- raising_unsupported_helpers: a method named UNSUPPORTED_HELPER, in any class of any src folder, that holds a `raise` or has no `return <value>`.
- unsupported_bodies: an operation that raises UNSUPPORTED_ERROR or calls self._unsupported and whose body is not exactly an optional docstring then `raise self._unsupported("<its own name>")`; and every call of a method named RAISING_HELPER.
- Each method returns one text per offender, "&lt;path relative to root>:&lt;line> &lt;reason>", sorted; [] when clean. Nothing is raised.

Module tests/conventions/entities/operations/test_entity_operations.py: class TestEntityOperations, parametrised over the four method names, asserting EntityOperationScanner(ROOT).&lt;rule>() == [].

### <a id="k06"></a>K06: Tests of the D578 wiring traits (logger, injected repositories, Notes, unsupported tests)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K16](#k16), [K80](#k80) |

**Files** (only this task may change them in its wave):

- `tests/conventions/entities/wiring/test_entity_wiring_scanner.py`
- `tests/conventions/entities/wiring/test_entity_wiring.py`

**Done when:** `uv run ruff check tests/conventions/entities/wiring` passes; `uv run pytest tests/conventions/entities/wiring -n 2` fails only because tests.conventions.entities.wiring.entity_wiring_scanner does not exist yet.

**Brief:**

Write the tests of the eighth to eleventh new rules of tests/conventions/ (acceptance criteria 15 to 18 of docs/tickets/T1.44/TICKET.md), from D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md, 'Choice' and 'Consequences'):
- Every service and repository defines its __init__, whose last parameter is `logger: Optional[Logger] = None`, and a base has no __init__.
- Each repository a service uses is an Optional[&lt;X>Repository] = None constructor parameter, built by default inside it, in an attribute named after the entity and never `repository`.
- The class's Notes: lists its unsupported operations and, for a service, its commands beyond the five.
- Each class with an unsupported operation has a parametrised test_unsupported_operations.py with pytest.raises(SEOperationNotSupportedError).
The file names are those of D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md): service/&lt;entity>/&lt;entity>.py and storage/&lt;entity>/&lt;entity>.py. (1) tests/conventions/entities/wiring/test_entity_wiring_scanner.py: one TestEntityWiringScanner class. Its fixture services in tmp_path are backend/&lt;service>/Dockerfile, pyproject.toml, src/erp_&lt;service>/service/&lt;entity>/&lt;entity>.py, storage/&lt;entity>/&lt;entity>.py, tests/service/&lt;entity>/... and tests/storage/&lt;entity>/.... Cover each breach and its clean twin: no __init__; logger not last; logger without its default or annotation; a base with __init__; a service that builds `RequestRepository(...)` with no parameter to give it, or outside the `self.x = x if x else XRepository(...)` fallback; an attribute named repository; a Notes: missing an unsupported operation or a command (names written ``name``); an unsupported operation with no test_unsupported_operations.py, or one without pytest.mark.parametrize. A class that supports all five operations needs no such file. (2) tests/conventions/entities/wiring/test_entity_wiring.py: a TestEntityWiring class, parametrised over the four rule names, asserting EntityWiringScanner(ROOT).&lt;rule>() == []. No Any or object in an annotation (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md). Write to the interface of this task.

Interface (the tests and the code meet on it): Module tests/conventions/entities/wiring/entity_wiring_scanner.py (no base class):

class EntityWiringScanner:
    SERVICE_OPERATIONS: ClassVar[Tuple[str, ...]] = ("create", "get", "update", "delete", "list")
    REPOSITORY_OPERATIONS: ClassVar[Tuple[str, ...]] = ("create", "read", "update", "delete", "list")
    LOGGER_PARAMETER: ClassVar[str] = "logger"
    LOGGER_ANNOTATION: ClassVar[str] = "Optional[Logger]"
    FORBIDDEN_ATTRIBUTE: ClassVar[str] = "repository"
    REPOSITORY_SUFFIX: ClassVar[str] = "Repository"
    UNSUPPORTED_TESTS: ClassVar[str] = "test_unsupported_operations.py"
    def __init__(self, root: Path) -> None
    def constructors_without_logger(self) -> List[str]
    def repositories_not_injected(self) -> List[str]
    def notes_missing_operations(self) -> List[str]
    def missing_unsupported_tests(self) -> List[str]

- Entity classes: every module-level class whose name ends in `Service` in a module under src/&lt;pkg>/service/, and every module-level class whose name ends in `Repository` in a module under src/&lt;pkg>/storage/, of every service found by tests.conventions.helpers.service_folders(root) (D579 files: service/&lt;entity>/&lt;entity>.py, storage/&lt;entity>/&lt;entity>.py). File names are never used to find them.
- constructors_without_logger: an entity class without its own __init__, or whose last parameter is not `logger` annotated Optional[Logger] with default None; and every class named BaseService or BaseRepository in a src folder (tests.conventions.helpers.source_folders(root)) that defines __init__.
- repositories_not_injected: in a service class, an attribute named FORBIDDEN_ATTRIBUTE; and a call of a name ending in REPOSITORY_SUFFIX that is not the fallback of `self.<attr> = <param> if <param> else <X>Repository(...)` in __init__, where &lt;param> is a parameter annotated Optional[&lt;X>Repository] with default None.
- notes_missing_operations: an entity class whose docstring's Notes: section does not name, as ``<name>``, each of its unsupported operations (an operation whose body is `raise self._unsupported(...)`) and, for a service, each public method beyond SERVICE_OPERATIONS.
- missing_unsupported_tests: an entity class with at least one unsupported operation and no UNSUPPORTED_TESTS file, under &lt;service>/tests/ in the folder that mirrors the class's module folder (tests/service/&lt;entity>/ for service/&lt;entity>/&lt;entity>.py, tests/storage/&lt;entity>/ for storage/&lt;entity>/&lt;entity>.py) or one of its sub-folders, that holds both `pytest.mark.parametrize` and `SEOperationNotSupportedError`.
- Each method returns one text per offender, "&lt;path relative to root>:&lt;line> &lt;reason>", sorted; [] when clean. Nothing is raised.

Module tests/conventions/entities/wiring/test_entity_wiring.py: class TestEntityWiring, parametrised over the four method names, asserting EntityWiringScanner(ROOT).&lt;rule>() == [].

### <a id="k07"></a>K07: Tests of the harness layout package without the old layout and the codemods

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K17](#k17), [K39](#k39) |

**Files** (only this task may change them in its wave):

- `tests/harness/layout/test_backend_layout.py`
- `tests/harness/layout/test_derived_files.py`
- `tests/harness/layout/test_model_importer_areas.py`
- `tests/harness/layout/commands/test_move_services_command.py`
- `tests/harness/layout/moves/`
- `tests/harness/layout/shapes/`

**Done when:** `uv run ruff check tests/harness/layout` passes; `uv run pytest tests/harness/layout -n 2` fails only on the cases of the old layout BackendLayout still reads.

**Brief:**

The layout codemods and the support of the old layout leave the harness (acceptance criterion 2 of docs/tickets/T1.44/TICKET.md). The sources are D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consequences'), D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md: the codemods are removed after the renames), TKT-27, and the single target tree of docs/technical/architecture/repository-layout.md. Rewrite their tests first. Delete the tests of the removed codemods: tests/harness/layout/commands/test_move_services_command.py and every file of tests/harness/layout/moves/ (its modules/ sub-folder included) and of tests/harness/layout/shapes/. Removing a test removes no code: move_modules.py itself stays until K17 runs, after the renames. In tests/harness/layout/test_backend_layout.py, test_derived_files.py and test_model_importer_areas.py, drop every case of a service at `backend/services/<service>` (now `backend/<service>`). Add cases proving the old layout is no longer read: BackendLayout.service_folders() does not list a folder under the old services folder, is_service_folder of a three-part old path is False, service_of of a file under the old folder returns no old-layout folder, and package_folders() and distributions() find only the D576 services. Keep tests/harness/layout/paths/test_retired_lines.py as it is. No Any or object in an annotation (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md), no | union. Write to the interface of this task.

Interface (the tests and the code meet on it): .claude/scripts/erp_harness/layout/backend_layout.py:

class BackendLayout:
    BACKEND: ClassVar[str] = "backend"
    LIBRARY_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({"models", "shared"})
    SERVICE_MARKER: ClassVar[str] = "Dockerfile"
    MANIFEST: ClassVar[str] = "pyproject.toml"
    PACKAGE_GLOBS: ClassVar[Tuple[str, ...]] = ("backend/models", "backend/shared/*", "plugins/*", "sdk")
    SERVICE_AREA: ClassVar[str] = r"backend/(?!(?:models|shared)(?![\w-]))[\w-]+(?!\.\w)"
    def __init__(self, root: Path, logger: Optional[Logger] = None) -> None
    def is_service_folder(self, folder: str) -> bool        # True only for backend/&lt;name>, &lt;name> visible, no dot, not a library folder
    def service_of(self, path: str) -> Optional[str]         # backend/&lt;name> or None
    def service_folders(self) -> List[str]                   # backend/&lt;name> holding a Dockerfile, sorted
    def package_folders(self) -> List[str]
    def package_of(self, path: str) -> Optional[str]
    def distributions(self) -> Dict[str, str]
- The SERVICES ClassVar (the D438 folder of `backend/services/<service>`, now `backend/<service>`) is removed.
- Removed modules: erp_harness/layout/commands/move_services_command.py, erp_harness/layout/commands/move_modules_command.py, the packages erp_harness/layout/moves/ and erp_harness/layout/shapes/, erp_harness/layout/models/service_move_report.py, erp_harness/layout/models/module_move.py, the exceptions se_service_move_error.py and se_module_move_*.py of erp_harness/layout/models/exceptions/, and the command files .claude/scripts/layout/move_services.py, move_modules.py and shape_codemod.py.
- Unchanged: erp_harness/layout/derived_files.py, model_importer_areas.py, ci_selection.py and paths/ keep their public classes and signatures.

### <a id="k08"></a>K08: Tests of harness checks and hooks without the old layout

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K17](#k17), [K39](#k39) |

**Files** (only this task may change them in its wave):

- `tests/harness/check_plan/test_check_plan_screens.py`
- `tests/harness/check_ticket/test_check_ticket_front_end.py`
- `tests/harness/check_touched/runs/test_check_touched_open_tickets.py`
- `tests/harness/check_touched/test_check_touched_layout.py`
- `tests/harness/check_touched/test_check_touched_selection.py`
- `tests/harness/checks/failures/test_checks_environment.py`
- `tests/harness/checks/gaps/test_checks_image_failures.py`
- `tests/harness/checks/gaps/test_checks_readmes.py`
- `tests/harness/checks/gaps/test_checks_structure_across_tickets.py`
- `tests/harness/checks/gaps/test_checks_trivy.py`
- `tests/harness/checks/moves/test_checks_empty_folders.py`
- `tests/harness/checks/moves/test_checks_moved_files.py`
- `tests/harness/checks/origin/test_checks_origin_develop.py`
- `tests/harness/checks/pre_push/test_checks_e2e.py`
- `tests/harness/checks/runs/test_checks_front_end.py`
- `tests/harness/checks/runs/test_checks_harness_python.py`
- `tests/harness/checks/runs/test_checks_python.py`
- `tests/harness/checks/test_checks.py`
- `tests/harness/checks/test_checks_lfs.py`
- `tests/harness/checks/pre_push/helpers.py`

**Done when:** `uv run ruff check tests/harness/check_plan tests/harness/check_ticket tests/harness/check_touched tests/harness/checks` passes; `uv run pytest tests/harness/check_touched -n 2` fails only on the cases of the old layout BackendLayout still reads.

**Brief:**

The harness no longer reads the old layout (acceptance criterion 2 of docs/tickets/T1.44/TICKET.md; D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consequences'; TKT-27). In the listed tests of check_plan, check_ticket, check_touched and checks, turn every fixture that builds a service at `backend/services/<service>` (now `backend/<service>`, with its Dockerfile) into the D576 layout, and drop the cases that prove both layouts are read. In tests/harness/check_touched/test_check_touched_layout.py, add a case proving that a file under the old services folder of `backend/services/x` (now `backend/x`) selects no service check. A test that states the T1.37 move itself (an empty-folder or moved-file check) keeps the move but writes the new path on the same line. A fixture file named after its layer (for example `customer_service.py`) follows D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md) and becomes `customer.py`. Do not touch tests/harness/layout/, which belongs to another task. The lines you change hold no Any or object annotation (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md). Write to the interface of this task.

Interface (the tests and the code meet on it): .claude/scripts/erp_harness/layout/backend_layout.py:

class BackendLayout:
    BACKEND: ClassVar[str] = "backend"
    LIBRARY_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({"models", "shared"})
    SERVICE_MARKER: ClassVar[str] = "Dockerfile"
    MANIFEST: ClassVar[str] = "pyproject.toml"
    PACKAGE_GLOBS: ClassVar[Tuple[str, ...]] = ("backend/models", "backend/shared/*", "plugins/*", "sdk")
    SERVICE_AREA: ClassVar[str] = r"backend/(?!(?:models|shared)(?![\w-]))[\w-]+(?!\.\w)"
    def __init__(self, root: Path, logger: Optional[Logger] = None) -> None
    def is_service_folder(self, folder: str) -> bool        # True only for backend/&lt;name>, &lt;name> visible, no dot, not a library folder
    def service_of(self, path: str) -> Optional[str]         # backend/&lt;name> or None
    def service_folders(self) -> List[str]                   # backend/&lt;name> holding a Dockerfile, sorted
    def package_folders(self) -> List[str]
    def package_of(self, path: str) -> Optional[str]
    def distributions(self) -> Dict[str, str]
- The SERVICES ClassVar (the D438 folder of `backend/services/<service>`, now `backend/<service>`) is removed.
- Removed modules: erp_harness/layout/commands/move_services_command.py, erp_harness/layout/commands/move_modules_command.py, the packages erp_harness/layout/moves/ and erp_harness/layout/shapes/, erp_harness/layout/models/service_move_report.py, erp_harness/layout/models/module_move.py, the exceptions se_service_move_error.py and se_module_move_*.py of erp_harness/layout/models/exceptions/, and the command files .claude/scripts/layout/move_services.py, move_modules.py and shape_codemod.py.
- Unchanged: erp_harness/layout/derived_files.py, model_importer_areas.py, ci_selection.py and paths/ keep their public classes and signatures. Also own tests/harness/checks/pre_push/helpers.py: add "models" to PACKAGE_PARTS so the clean-tree fixtures copy erp_harness/models/, which ci_selection.py imports (json_types, D577). (plan change approved by the person, 2026-12-02)

### <a id="k09"></a>K09: Tests of harness tickets, reports and team tools without the old layout

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K17](#k17), [K39](#k39) |

**Files** (only this task may change them in its wave):

- `tests/harness/efficiency/helpers.py`
- `tests/harness/format_edited/test_format_edited.py`
- `tests/harness/guard_ownership/helpers.py`
- `tests/harness/planner_facts/test_planner_facts.py`
- `tests/harness/repair/cycles/helpers.py`
- `tests/harness/roadmap_gantt/helpers.py`
- `tests/harness/roadmap_gantt/test_roadmap_gantt_areas.py`
- `tests/harness/roadmap_gantt/test_roadmap_gantt_pilots.py`
- `tests/harness/signals/test_signals.py`
- `tests/harness/tickets/file_lock/helpers.py`
- `tests/harness/tickets/file_lock/test_tickets_file_lock_derived.py`
- `tests/harness/tickets/file_lock/test_tickets_file_lock_lock_files.py`
- `tests/harness/tickets/helpers.py`
- `tests/harness/tickets/test_tickets.py`
- `tests/harness/tickets/test_tickets_area_lock.py`
- `tests/harness/weakening/test_weakening.py`
- `tests/harness/wiring/test_agent_definitions.py`
- `tests/harness/wiring/test_ticket_workflows.py`
- `tests/harness/worker_handoff/helpers.py`
- `tests/harness/worker_record/test_worker_record.py`
- `tests/harness/workflows/gate_output/test_gate_output_size.py`
- `tests/layout/test_uv_workspace.py`

**Done when:** `uv run ruff check` passes on the listed files; `uv run pytest tests/harness/tickets/test_tickets_area_lock.py tests/harness/roadmap_gantt -n 2` fails only on the cases of the old layout BackendLayout still reads.

**Brief:**

The harness and the start rule no longer read the old layout (acceptance criteria 2 and 6 of docs/tickets/T1.44/TICKET.md). D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consequences') says the harness, the CI and the start rule read both layouts until T1.44 removes the support of the old one. In the listed tests, turn every fixture that names a service at `backend/services/<service>` (now `backend/<service>`) into the D576 layout, and drop the cases that prove both layouts are read. In tests/harness/tickets/test_tickets_area_lock.py, add a case proving that an area written under the old services folder of `backend/services/x` (now `backend/x`) is no service area. In tests/harness/roadmap_gantt/test_roadmap_gantt_areas.py, add one proving that the area resolver gives no service for it. A fixture file named after its layer follows D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md). Do not touch tests/harness/layout/, which belongs to another task. The lines you change hold no Any or object annotation (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md). Write to the interface of this task.

Interface (the tests and the code meet on it): .claude/scripts/erp_harness/layout/backend_layout.py:

class BackendLayout:
    BACKEND: ClassVar[str] = "backend"
    LIBRARY_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({"models", "shared"})
    SERVICE_MARKER: ClassVar[str] = "Dockerfile"
    MANIFEST: ClassVar[str] = "pyproject.toml"
    PACKAGE_GLOBS: ClassVar[Tuple[str, ...]] = ("backend/models", "backend/shared/*", "plugins/*", "sdk")
    SERVICE_AREA: ClassVar[str] = r"backend/(?!(?:models|shared)(?![\w-]))[\w-]+(?!\.\w)"
    def __init__(self, root: Path, logger: Optional[Logger] = None) -> None
    def is_service_folder(self, folder: str) -> bool        # True only for backend/&lt;name>, &lt;name> visible, no dot, not a library folder
    def service_of(self, path: str) -> Optional[str]         # backend/&lt;name> or None
    def service_folders(self) -> List[str]                   # backend/&lt;name> holding a Dockerfile, sorted
    def package_folders(self) -> List[str]
    def package_of(self, path: str) -> Optional[str]
    def distributions(self) -> Dict[str, str]
- The SERVICES ClassVar (the D438 folder of `backend/services/<service>`, now `backend/<service>`) is removed.
- Removed modules: erp_harness/layout/commands/move_services_command.py, erp_harness/layout/commands/move_modules_command.py, the packages erp_harness/layout/moves/ and erp_harness/layout/shapes/, erp_harness/layout/models/service_move_report.py, erp_harness/layout/models/module_move.py, the exceptions se_service_move_error.py and se_module_move_*.py of erp_harness/layout/models/exceptions/, and the command files .claude/scripts/layout/move_services.py, move_modules.py and shape_codemod.py.
- Unchanged: erp_harness/layout/derived_files.py, model_importer_areas.py, ci_selection.py and paths/ keep their public classes and signatures.

### <a id="k10"></a>K10: Tests of the typed JSON aliases of erp_harness and erp_ci

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K18](#k18) |

**Files** (only this task may change them in its wave):

- `tests/harness/json_types/test_json_types.py`
- `tests/ci/json_types/test_json_types.py`

**Done when:** `uv run ruff check tests/harness/json_types tests/ci/json_types` passes; the tests fail only because the two modules do not exist yet.

**Brief:**

D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md, 'Consequences') gives the harness its own typed JSON alias in erp_harness and in erp_ci, defined as a class attribute rather than at module level. Write tests/harness/json_types/test_json_types.py, a TestJsonTypes class importing erp_harness.models.json_types.JsonTypes, and tests/ci/json_types/test_json_types.py, a TestJsonTypes class importing erp_ci.models.json_types.JsonTypes. Each asserts that:
- JsonTypes.Value and JsonTypes.Object are typing.TypeAliasType;
- the members of JsonTypes.Value.__value__ include NoneType, bool, int, float and str, and a List and a Dict of the alias itself;
- the origin of JsonTypes.Object.__value__ is dict with str keys.
No Any or object in an annotation, and no | union. Write to the interface of this task.

Interface (the tests and the code meet on it): Module .claude/scripts/erp_harness/models/json_types.py (with .claude/scripts/erp_harness/models/__init__.py), and the same in .github/scripts/erp_ci/models/json_types.py (with .github/scripts/erp_ci/models/__init__.py):

class JsonTypes:
    """The typed JSON of the harness (D577). ..."""
    type Value = Union[None, bool, int, float, str, List[Value], Dict[str, Value]]
    type Object = Dict[str, JsonTypes.Value]

- Callers write JsonTypes.Value for any JSON value and JsonTypes.Object for a JSON object, in place of Any, object and Dict[str, object].
- No code at module level; standard library only.

### <a id="k11"></a>K11: Tests of the done tickets' document rewriter and of RepositoryPaths on docs/tickets/

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K22](#k22), [K39](#k39) |

**Files** (only this task may change them in its wave):

- `tests/harness/layout/paths/test_ticket_documents_rewriter.py`
- `tests/harness/layout/commands/test_rewrite_ticket_documents_command.py`
- `tests/layout/test_repository_paths.py`

**Done when:** `uv run ruff check tests/harness/layout/paths tests/harness/layout/commands tests/layout/test_repository_paths.py` passes; the new tests fail only because the rewriter, its command and the RepositoryPaths change do not exist yet.

**Brief:**

The sources are D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consequences': T1.44 rewrites the documents of the done tickets, so that their check scripts still print nothing), D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md: the renamed paths are rewritten like the other moved paths) and acceptance criteria 3, 4 and 23 of docs/tickets/T1.44/TICKET.md.
(1) tests/harness/layout/paths/test_ticket_documents_rewriter.py, a TestTicketDocumentsRewriter class. rewrite_text turns `backend/services/devops/src/x.py` into `backend/devops/src/x.py`, and leaves as it is a line that states the move (`backend/services/devops` moved to `backend/devops`). It replaces an old file path or an old dotted module of `moves` by the new one only as a whole path or name, never inside a longer name that starts with it, the longest first: for example `erp_platform.service.contracts.contract_service` becomes `erp_platform.service.contracts.contract`, and `contract_service_extra` is left. It is idempotent. rewrite_ticket rewrites the .md, .json and .yaml files of docs/tickets/&lt;ID>/ in tmp_path, leaves other files and other tickets alone, and returns the changed paths sorted.
(2) tests/harness/layout/commands/test_rewrite_ticket_documents_command.py, a TestRewriteTicketDocumentsCommand class that runs .claude/scripts/layout/rewrite_ticket_documents.py as a child process, with --root tmp_path. It rewrites the given tickets and prints each file. With --check it rewrites nothing and returns 1 when a file would change, 0 when none would. An unreadable or malformed moves file returns 2 with a message on stderr. A call without --ticket is a usage error.
(3) tests/layout/test_repository_paths.py: the ticket documents are now scanned for retired paths. A TICKET.md naming the old services folder of `backend/services/x`, with no `backend/x` on its line, is a problem; one stating the move is not. A dead link in a ticket document is still not reported, and node_modules is still not scanned. test_the_repository_names_no_dead_path still runs on the whole repository.
No Any or object annotation (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md). Write to the interface of this task.

Interface (the tests and the code meet on it): Module .claude/scripts/erp_harness/layout/paths/ticket_documents_rewriter.py:

class TicketDocumentsRewriter:
    TICKETS: ClassVar[str] = "docs/tickets"
    SUFFIXES: ClassVar[Tuple[str, ...]] = (".md", ".json", ".yaml")
    def __init__(self, root: Path, moves: Dict[str, str], logger: Optional[Logger] = None) -> None
    def rewrite_text(self, text: str) -> str
    def rewrite_ticket(self, ticket: str) -> List[str]
- rewrite_text: each line through RetiredLines().rewrite_line (erp_harness.layout.paths.retired_lines; `backend/services/<service>` becomes `backend/<service>`), then each key of `moves` (an old file path or dotted module) replaced by its value, longest key first, only where the key is not followed by a letter, a digit, "_" or "-"; idempotent.
- rewrite_ticket("T1.20"): rewrites in place every file with a suffix of SUFFIXES under &lt;root>/docs/tickets/T1.20/, returns the relative paths of the changed files, sorted. A missing ticket folder returns [].

Module .claude/scripts/erp_harness/layout/commands/rewrite_ticket_documents_command.py:

class RewriteTicketDocumentsCommand(HarnessCommand):   # erp_harness.commands.harness_command
    def handle(self, argv: List[str]) -> int
- Usage: rewrite_ticket_documents.py --moves &lt;yaml> --ticket &lt;ID> [--ticket &lt;ID> ...] [--root &lt;root>] [--check]. The moves file is YAML with one mapping `moves:` of old path or dotted module to new one.
- Prints each rewritten file and returns 0; with --check rewrites nothing, prints each file that would change, returns 1 when any would, else 0; an unreadable or malformed moves file prints a message to stderr and returns 2; a usage error returns 2 (argparse).

Command file .claude/scripts/layout/rewrite_ticket_documents.py: the block of AGENT.md 'Harness code', running RewriteTicketDocumentsCommand().main(sys.argv[1:]).

.claude/scripts/erp_harness/layout/paths/repository_paths.py: RepositoryPaths keeps its constructor and public methods (scanned_files, link_problems, build_path_problems, retired_path_problems, problems); retired_path_problems() now reads docs/tickets/ too; link_problems() still leaves docs/tickets/ out.

### <a id="k12"></a>K12: Tests of tests/conventions/ without the transition lists

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K19](#k19), [K80](#k80) |

**Files** (only this task may change them in its wave):

- `tests/conventions/layouts/test_layout_pending.py`
- `tests/conventions/layouts/test_shapes_pending.py`
- `tests/conventions/layouts/test_new_layout_services.py`
- `tests/conventions/layouts/test_transition_removed.py`
- `tests/conventions/scanner/test_new_packages.py`
- `tests/conventions/scanner/test_convention_scanner.py`
- `tests/conventions/scanner/test_plugin_and_sdk_imports.py`
- `tests/conventions/scanner/test_shared_library_imports.py`
- `tests/conventions/scanner/test_shared_models_imports.py`
- `tests/conventions/shapes/test_grouped_files.py`
- `tests/conventions/shapes/test_shape_scanner.py`
- `tests/conventions/entities/test_entity_layer_scanner.py`
- `tests/conventions/entrypoints/test_command_line_scanner.py`
- `tests/conventions/shared_names/test_shared_name_scanner.py`

**Done when:** `uv run ruff check tests/conventions` passes; `uv run pytest tests/conventions/layouts/test_transition_removed.py tests/conventions/entities/test_entity_layer_scanner.py -n 2` fails only on what helpers.py and EntityLayerScanner still define or lack.

**Brief:**

The transition of tests/conventions/ ends (acceptance criteria 1, 19 and 21 of docs/tickets/T1.44/TICKET.md). D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consequences') has T1.44 remove the list and the support of the old layout. D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md) takes devops out of ENTITY_LAYERS_PENDING. D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md) puts the entity files at service/&lt;entity>/&lt;entity>.py and storage/&lt;entity>/&lt;entity>.py, with the list of entity-named files in tests/conventions/helpers.py. Rewrite the tests first:
- Delete tests/conventions/layouts/test_layout_pending.py and test_shapes_pending.py.
- In the other listed test files, turn the fixtures that build a service at `backend/services/<service>` (now `backend/<service>`) into the D576 layout, a backend/&lt;service>/ folder with its Dockerfile, and drop every test of a package skipped by a pending list.
- In tests/conventions/entities/test_entity_layer_scanner.py, move the fixtures to the D579 names (`service/customer/customer.py`, `storage/customer/customer.py`), and add a case where a `customer_service.py` file is no entity file.
- In tests/conventions/entrypoints/test_command_line_scanner.py, the fixture `client_service.py` becomes `client.py`.
- Write tests/conventions/layouts/test_transition_removed.py, a TestTransitionRemoved class asserting that tests.conventions.helpers no longer defines LAYOUT_PENDING, SHAPES_PENDING, ENTITY_LAYERS_PENDING, SERVICES_FOLDER, layout_pending, shapes_pending or layout_converted. It also asserts that BACKEND_NON_SERVICE_FOLDERS is frozenset({"models", "shared"}); that no glob of SOURCE_GLOBS or TEST_GLOBS names the folder of `backend/services/*` (now `backend/*`); that service_folders(tmp_path) finds backend/&lt;name>/ holding a Dockerfile and nothing else; that FORCED_ANNOTATIONS is a frozenset of strings; and that ENTITY_NAMED_FILES equals the four entries of the interface.
Keep every other test of these files. No Any or object in an annotation (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md). Layout reference: docs/specs/06-decisions/technical/d438-repository-layout.md as revised by D576. Write to the interface of this task.

Interface (the tests and the code meet on it): tests/conventions/helpers.py after the change:
- Removed: SERVICES_FOLDER (the D438 folder of `backend/services/<service>`, now `backend/<service>`), LAYOUT_PENDING, SHAPES_PENDING, ENTITY_LAYERS_PENDING, layout_pending(), shapes_pending(), layout_converted(); the globs of `backend/services/*/src` and `backend/services/*/tests` (now `backend/*/src` and `backend/*/tests`) left out of SOURCE_GLOBS and TEST_GLOBS.
- BACKEND_NON_SERVICE_FOLDERS: FrozenSet[str] = frozenset({"models", "shared"}).
- Kept with the same signatures: ROOT, BACKEND_FOLDER, SERVICE_MARKER, PACKAGE_GLOBS, SOURCE_GLOBS, TEST_GLOBS, SHARED_MODELS_SOURCE, SHARED_LIBRARY_SOURCE_GLOB, PLUGIN_AND_SDK_SOURCE_GLOBS, SHARED_MODELS_PACKAGE, ALLOWED_IMPORTS, CLOSED_SERVICES, OPEN_SERVICE_LAYERS, PYDANTIC_BASES, THIRD_PARTY_ATTRIBUTES, RUNNABLE_BASES, ROUTER_NAME, ROUTER_CLASS, DEPENDENCIES_FILE, METHOD_BANNERS, FRONTEND_FOLDER, NPM_SCOPE, FOLDER_LIMIT, FOLDER_LIMIT_IGNORES, SKIPPED_FOLDERS, service_folders(root: Path) -> List[Path] (only the folders backend/&lt;name>/ holding a Dockerfile, models and shared and hidden or _ folders left out), service_source_folders(root: Path) -> List[Path], package_folders(root: Path) -> List[Path], source_folders(root: Path) -> List[Path], package_test_folders(root: Path) -> List[Path], distribution_name(package_folder: Path) -> Optional[str], closed_service(package_folder: Path) -> bool.
- Added: FORCED_ANNOTATIONS: FrozenSet[str], the names of the functions whose signature Python or a third-party base forces to name Any or object, one per line with a comment naming who forces it.
- Added: ENTITY_NAMED_FILES: Dict[str, str], each file of backend/, plugins/ or sdk/ named after an entity whose own name ends in _service, _repository, _store, _response or _request (D579), its path relative to the root (POSIX) to the entity's class name, exactly: {"backend/devops/src/erp_devops/models/requests/bug_or_feature_request.py": "BugOrFeatureRequest", "backend/devops/tests/models/requests/test_bug_or_feature_request.py": "BugOrFeatureRequest", "backend/models/src/erp_models/testing/stand_in/stand_in_request.py": "StandInRequest", "backend/models/tests/testing/stand_in/test_stand_in_request.py": "StandInRequest"}.
- EntityLayerScanner (tests/conventions/entities/entity_layer_scanner.py) keeps its public methods and signatures and finds the entity files under their D579 names: service/&lt;entity>/&lt;entity>.py holds &lt;Entity>Service and storage/&lt;entity>/&lt;entity>.py holds &lt;Entity>Repository; a file still named &lt;entity>_service.py or &lt;entity>_repository.py is no entity file.
- The shape, exception and shared-name scanners keep their public methods and signatures and judge every package, with no pending list.

Also own tests/conventions/shared_names/test_shared_name_scanner.py (plan change approved by the person, 2026-12-02): its test test_a_package_pending_the_layout_is_skipped (line 142) expects backend/devops to be skipped through the pending-layout list, which this ticket removes (D576, D578). Rewrite it so a devops package is judged like any other package (its shared names are reported, no pending skip), and change nothing else in the file.

### <a id="k46"></a>K46: Tests of the D579 rule: no product file named after its layer or kind

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K48](#k48), [K49](#k49), [K47](#k47) |

**Files** (only this task may change them in its wave):

- `tests/conventions/file_names/test_layer_name_scanner.py`
- `tests/conventions/file_names/test_layer_names.py`

**Done when:** `uv run ruff check tests/conventions/file_names` passes; `uv run pytest tests/conventions/file_names -n 2` fails only because tests.conventions.file_names.layer_name_scanner does not exist yet.

**Brief:**

Write the tests of the twelfth new rule of tests/conventions/ (acceptance criteria 21 and 22 of docs/tickets/T1.44/TICKET.md), from D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md, 'Choice' and 'Consequences'). No Python file of backend/, plugins/ or sdk/, in src/ or tests/ and test files included, has a name that, without .py, ends in _service, _repository, _store, _response or _request, unless its path is listed in tests/conventions/helpers.py with the entity it is named after. A listed path that names no file is an error too, as the harness backlog's test does (TKT-33). (1) tests/conventions/file_names/test_layer_name_scanner.py: one TestLayerNameScanner class with fixture trees in tmp_path, built the way the other scanner tests of tests/conventions/ build packages: a service backend/&lt;service>/ with its Dockerfile and pyproject.toml, a library backend/shared/&lt;lib>/ with its pyproject.toml, a plugin plugins/&lt;plugin>/ and sdk/. Parametrise the breaches over the five suffixes and over src/ and tests/: `service/customers/customer_service.py`, `storage/outbox_store.py`, `tests/service/customers/test_customer_service.py`, `api/problems/problem_response.py`, `schema/customer_request.py`. Cases that must pass: `service/customers/customer.py`; a path given in `listed`; a name that only contains a suffix (`service_level.py`, `request_context.py`); the structural names (`exceptions/customer_exceptions.py`, `exceptions/storage_errors.py`, `enums.py`, `conftest.py`, `helpers.py`); a file of the repository's tests/, of qa/, of .claude/ or of .github/ ending in a suffix (never read). listed_paths_missing reports a listed path that names no file, and not one that does. (2) tests/conventions/file_names/test_layer_names.py: a TestLayerNames class, parametrised over the two method names, asserting LayerNameScanner(ROOT).&lt;rule>() == [] on the repository. Follow AGENT.md, Tests: one class a file, tests named as sentences, no Any or object annotation (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md), no | union. The folder tests/conventions/file_names/ is new: keep it under five files. Write to the interface of this task.

Interface (the tests and the code meet on it): Module tests/conventions/file_names/layer_name_scanner.py (no base class):

class LayerNameScanner:
    SUFFIXES: ClassVar[Tuple[str, ...]] = ("_service", "_repository", "_store", "_response", "_request")
    def __init__(self, root: Path, listed: Optional[Dict[str, str]] = None) -> None   # listed defaults to tests.conventions.helpers.ENTITY_NAMED_FILES
    def layer_named_files(self) -> List[str]
    def listed_paths_missing(self) -> List[str]

- Reads every .py file under the src/ and tests/ folders of every package of tests.conventions.helpers.package_folders(root) (backend/models, backend/shared/&lt;lib>, backend/&lt;service>, plugins/&lt;plugin>, sdk); folders of tests.conventions.helpers.SKIPPED_FOLDERS left out. The repository's tests/, qa/, .claude/ and .github/ are never read.
- layer_named_files: each such file whose name without ".py" ends in one of SUFFIXES and whose path relative to root (POSIX) is not a key of `listed`; one text per file, "&lt;path relative to root> ends in &lt;suffix>", sorted.
- listed_paths_missing: each key of `listed` that names no file under root; one text per key, "&lt;path> (&lt;entity>) names no file", sorted.
- Both return [] when clean. Nothing is raised.

tests.conventions.helpers.ENTITY_NAMED_FILES: Dict[str, str], path relative to the root to the entity's class name, exactly: {"backend/devops/src/erp_devops/models/requests/bug_or_feature_request.py": "BugOrFeatureRequest", "backend/devops/tests/models/requests/test_bug_or_feature_request.py": "BugOrFeatureRequest", "backend/models/src/erp_models/testing/stand_in/stand_in_request.py": "StandInRequest", "backend/models/tests/testing/stand_in/test_stand_in_request.py": "StandInRequest"}.

Module tests/conventions/file_names/test_layer_names.py: class TestLayerNames, parametrised over the two method names, asserting LayerNameScanner(ROOT).&lt;rule>() == [] (ROOT from tests.conventions.helpers).

### <a id="k50"></a>K50: Convention test: the logger is the last constructor argument

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K51](#k51) |

**Files** (only this task may change them in its wave):

- `tests/conventions/loggers/test_logger_argument_scanner.py`
- `tests/conventions/loggers/test_logger_arguments.py`

**Done when:** `uv run ruff check tests/conventions/loggers` passes; `uv run pytest tests/conventions/loggers -n 2` fails only because tests.conventions.loggers.logger_argument_scanner does not exist yet.

**Brief:**

Ticket T1.44 (docs/tickets/T1.44/TICKET.md), plan change asked by the person on 2026-12-01: AGENT.md 'Logging' says classes outside models that log take the logger as their last constructor argument, `logger: Optional[Logger] = None`, set with `self.logger = logger if logger else getLogger(__name__)`. No convention test enforces it, and the repository breaks it. Write the tests first: tests/conventions/loggers/test_logger_argument_scanner.py (one TestLoggerArgumentScanner class, fixtures built in tmp_path: one case per breach kind 1 to 4 of the interface that must be reported, and compliant cases that must not — the AGENT.md form, a class passing logger to super().__init__(logger), a base class without __init__ whose logging subclasses comply, a class that never reads self.logger, a models/ package) and tests/conventions/loggers/test_logger_arguments.py (one TestLoggerArguments class asserting LoggerArgumentScanner(repository root).breaches() == []). Follow the shape of the other folders of tests/conventions/ (e.g. tests/conventions/endpoints/). Module tests/conventions/loggers/logger_argument_scanner.py (no base class):

class LoggerArgumentScanner:
    ASSIGNMENT: ClassVar[str] = "self.logger = logger if logger else getLogger(__name__)"
    ANNOTATION: ClassVar[str] = "Optional[Logger]"
    def __init__(self, root: Path) -> None
    def breaches(self) -> List[str]

- It reads every Python file under src/ of the packages of backend/ (services, backend/shared/*, backend/models excluded since models never log), plugins/*/src and sdk/src, skipping any models/ package.
- A class logs when its body reads self.logger. Each breach is one string "&lt;path>:&lt;line> &lt;Class>: &lt;reason>", sorted, for:
  1. a logging class whose __init__ does not take logger as its LAST parameter;
  2. a logger parameter not annotated exactly Optional[Logger] or whose default is not None;
  3. an __init__ that neither assigns self.logger with exactly ASSIGNMENT nor passes logger as the last argument of super().__init__(...);
  4. a logging class with no __init__ of its own that no scanned class subclasses (a base class with no __init__ is allowed only when every scanned subclass that logs satisfies 1 to 3).

### <a id="k52"></a>K52: Convention test: every Internal Helpers method starts with an underscore

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K53](#k53) |

**Files** (only this task may change them in its wave):

- `tests/conventions/banners/test_internal_helper_scanner.py`
- `tests/conventions/banners/test_internal_helpers.py`

**Done when:** `uv run pytest tests/conventions/banners/test_internal_helper_scanner.py -n 2` fails only for want of the scanner module before K53 and passes after it; test_internal_helpers.py lists every breach of the repository.

**Brief:**

Plan change approved by the person on 2026-12-01 (criterion 28): every method under a class's "Internal Helpers Methods" banner starts with an underscore (`_collect`, never `collect`), as in backend/devops/src/erp_devops/service/masking/masker.py, which breaks it today. Write the tests first. test_internal_helper_scanner.py drives InternalHelperScanner on fixture trees written under tmp_path: a helper without an underscore is reported as 'path:line Class.method', a helper with one is not, a public method above or below the banners is not, an async helper is checked like a sync one, a @field_validator placed under the banner is reported, a class without banners is ignored, and the result is sorted. test_internal_helpers.py runs the scanner on the repository root and asserts breaches() == [], with a message listing them. Interface (the tests and the code meet on it): Module tests/conventions/banners/internal_helper_scanner.py (no base class):

class InternalHelperScanner:
    BANNER: ClassVar[str] = "Internal Helpers Methods"
    PUBLIC_BANNER: ClassVar[str] = "Publicly Exposed Methods"
    def __init__(self, root: Path) -> None
    def breaches(self) -> List[str]

breaches() returns one 'path:line Class.method' per method (def or async def) declared after a class's 'Internal Helpers Methods' banner comment and before its 'Publicly Exposed Methods' banner (or the end of the class) whose name does not start with '_', sorted, for every Python file of backend/, plugins/, sdk/, tests/ and the harness (.claude/scripts, .claude/hooks, .claude/skills/*/scripts, .github/scripts), virtual environments and node_modules left out. A Pydantic validator (@field_validator, @model_validator) under that banner is a breach too: it is fixed by moving it above the banners, where AGENT.md's File shape puts validators, not by renaming it.

### <a id="k55"></a>K55: Tests of D580: one folder per entity, front-end entity folders, one module per purpose

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K56](#k56), [K73](#k73) |

**Files** (only this task may change them in its wave):

- `tests/conventions/entity_folders/test_entity_folder_scanner.py`
- `tests/conventions/entity_folders/test_entity_folders.py`
- `tests/conventions/front_ends/test_front_end_folder_scanner.py`
- `tests/conventions/front_ends/test_front_end_folders.py`

**Done when:** `uv run pytest tests/conventions/entity_folders tests/conventions/front_ends --collect-only -q` collects the tests; they fail only for want of the scanners before K56.

**Brief:**

Write the tests of the three rules of D580 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md, Choice and Consequences). (1) Back end: below each layer folder (api/v1/, service/, storage/, models/, and below each kind folder of erp_models) of every package of backend/ (the services, backend/models, backend/shared/*), plugins/* and sdk/, in src/ and tests/, a folder holds only files whose name (test_ removed for a test file, _exceptions or _errors removed in an exceptions/ folder, judged against the folder above it) starts with the folder's entity: the folder's name made singular (ies to y, a final s dropped but for ss: request_budgets gives request_budget, audit stays audit). __init__.py, conftest.py, helpers.py and enums.py are always allowed. The folders about no entity are listed in NO_ENTITY_FOLDERS of tests/conventions/helpers.py (path to reason) and skipped, and a listed path that names no folder is reported. (2) Front ends: in every app of frontend/ that has a package.json and a src/ (frontend/packages/ left out), a file that sits directly in src/api/, src/components/, src/composables/, src/stores/, src/views/ or src/locales/ instead of in a sub-folder is reported. (3) In each such app's src/, two files of the same name, but index.ts, are reported with their paths. Scanner tests build fixtures in tmp_path, one per breach and one tree that passes; the repository tests assert the three lists are empty. Write to the interface of this task. (plan change approved by the person, 2026-12-02)

### <a id="k68"></a>K68: Tests of the complete Google sections: Args, Returns and Raises

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K69](#k69) |

**Files** (only this task may change them in its wave):

- `tests/conventions/docstrings/completeness/test_docstring_completeness_scanner.py`
- `tests/conventions/docstrings/completeness/test_docstring_completeness.py`

**Done when:** `uv run pytest tests/conventions/docstrings/completeness --collect-only -q` collects the tests; the scanner tests fail only for want of the scanner (ImportError) before K69.

**Brief:**

Write the tests of a new rule of tests/conventions/, from AGENT.md 'Docstrings and comments' ("Use Args:, Returns: and Raises: wherever they apply") and the Google sections of D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'). Scope: the same files as DocstringSectionScanner (tests/conventions/docstrings/docstring_section_scanner.py): every Python file of backend/, plugins/, sdk/ and the harness (.claude/scripts, .claude/hooks, .claude/skills/*/scripts, .github/scripts), tests left out. A function or method with a docstring is incomplete when: a parameter but self and cls (and *args, **kwargs by their names) is not listed under Args:; it returns a value (a return annotation other than None and NoReturn) and has neither Returns: nor Yields:; its own body (not a nested definition) holds a raise statement and it has no Raises:. A definition without a docstring is not judged here. test_docstring_completeness_scanner.py builds fixtures in tmp_path, one per breach and one complete docstring that passes, and asserts the exact entries; test_docstring_completeness.py asserts DocstringCompletenessScanner(ROOT).incomplete_docstrings() == [] on the repository. Write to the interface of this task. (plan change approved by the person, 2026-12-02)

### <a id="k13"></a>K13: DocstringSectionScanner: only Google sections after the summary line

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K03](#k03) | [K23](#k23), [K24](#k24), [K25](#k25), [K26](#k26), [K27](#k27), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33), [K34](#k34), [K35](#k35), [K37](#k37), [K38](#k38), [K54](#k54), [K65](#k65), [K66](#k66), [K67](#k67) |

**Files** (only this task may change them in its wave):

- `tests/conventions/docstrings/docstring_section_scanner.py`

**Done when:** `uv run pytest tests/conventions/docstrings/test_docstring_section_scanner.py -n 2` passes and `uv run ruff check tests/conventions/docstrings` passes.

**Brief:**

Write tests/conventions/docstrings/docstring_section_scanner.py to the interface of this task, so that tests/conventions/docstrings/test_docstring_section_scanner.py passes (acceptance criterion 10 of docs/tickets/T1.44/TICKET.md; D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'). Take the shape of tests/conventions/entities/entity_layer_scanner.py: one class, ClassVar constants, the banners, and docstrings of its own that follow the rule it enforces. No Any or object annotation and no | union. Read the docstrings with ast, and their indentation with inspect.cleandoc. test_docstring_sections.py fails on the repository until the sweep tasks have rewritten the docstrings, which is expected. Keep each offender text short and precise so that the sweeps can use it.

Interface (the tests and the code meet on it): Module tests/conventions/docstrings/docstring_section_scanner.py (no base class):

class DocstringSectionScanner:
    GOOGLE_SECTIONS: ClassVar[Tuple[str, ...]] = ("Attributes:", "Args:", "Returns:", "Yields:", "Raises:", "Notes:")
    FORM_FEED: ClassVar[str] = "\f"
    def __init__(self, root: Path) -> None
    def prose_outside_sections(self) -> List[str]

- Reads every module, class, function and method docstring (nested ones included) of the src folders of every package (tests.conventions.helpers.source_folders(root)) and of every harness file (tests.conventions.harness.harness_files.HarnessFiles(root).all_files()); every tests folder is left out.
- The first line is the summary. After it, every non-blank line at the docstring's own indentation must be one of GOOGLE_SECTIONS; lines indented under a header belong to it.
- In a docstring holding a line equal to FORM_FEED once stripped (an endpoint's), the lines before that line are its OpenAPI description and are allowed.
- Returns one text per offending docstring, "&lt;path relative to root>:&lt;line> &lt;name>: &lt;first offending line, stripped, cut to 60 characters>", sorted; [] when clean. Nothing is raised.

Module tests/conventions/docstrings/test_docstring_sections.py: class TestDocstringSections asserting DocstringSectionScanner(ROOT).prose_outside_sections() == [].

### <a id="k14"></a>K14: EndpointScanner: async endpoints and the \f docstring

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K04](#k04) | [K23](#k23), [K25](#k25), [K26](#k26), [K27](#k27), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33), [K34](#k34), [K35](#k35), [K37](#k37), [K38](#k38), [K54](#k54), [K65](#k65), [K66](#k66), [K67](#k67) |

**Files** (only this task may change them in its wave):

- `tests/conventions/endpoints/endpoint_scanner.py`

**Done when:** `uv run pytest tests/conventions/endpoints/test_endpoint_scanner.py -n 2` passes and `uv run ruff check tests/conventions/endpoints` passes.

**Brief:**

Write tests/conventions/endpoints/endpoint_scanner.py to the interface of this task, so that the tests of tests/conventions/endpoints/ pass (acceptance criteria 8 and 9 of docs/tickets/T1.44/TICKET.md; D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'). Follow the shape of tests/conventions/entities/entity_layer_scanner.py: one class, ClassVar constants above the constructor, the two banners, and Google docstrings with only sections after the summary line. No Any or object annotation and no | union. Use ast. Once Python reads a docstring, its \f is the form-feed character. test_endpoints.py runs the rules on the repository. If an endpoint of backend/devops or backend/platform breaks a rule, report it in your result for the sweep task of that package (K27 or K35) rather than changing its code.

Interface (the tests and the code meet on it): Module tests/conventions/endpoints/endpoint_scanner.py (no base class):

class EndpointScanner:
    ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({"get", "post", "put", "patch", "delete", "head", "options", "api_route", "websocket"})
    FORM_FEED: ClassVar[str] = "\f"
    GOOGLE_SECTIONS: ClassVar[Tuple[str, ...]] = ("Attributes:", "Args:", "Returns:", "Yields:", "Raises:", "Notes:")
    def __init__(self, root: Path) -> None
    def sync_endpoints(self) -> List[str]
    def endpoint_docstrings_without_form_feed(self) -> List[str]
    def form_feeds_outside_endpoints(self) -> List[str]

- An endpoint is a module-level function of a file under &lt;service>/src/&lt;pkg>/api/ of a service found by tests.conventions.helpers.service_folders(root) (a folder backend/&lt;name>/ holding a Dockerfile), decorated with @&lt;name>.&lt;one of ROUTE_METHODS>(...).
- sync_endpoints: each endpoint written `def`, not `async def`.
- endpoint_docstrings_without_form_feed: each endpoint with no docstring, or whose docstring has no line equal to FORM_FEED once stripped, or no non-blank line before it, or, after it, a non-blank line at the docstring's own indentation that is not one of GOOGLE_SECTIONS (lines indented under a header belong to it).
- form_feeds_outside_endpoints: each module, class, function or method docstring holding FORM_FEED that is not an endpoint's, in the src folders of every package (tests.conventions.helpers.source_folders(root)) and in every harness file (tests.conventions.harness.harness_files.HarnessFiles(root).all_files()); tests folders left out.
- Each method returns one text per offender, "&lt;path relative to root>:&lt;line> &lt;reason>", sorted; [] when clean. Nothing is raised.

Module tests/conventions/endpoints/test_endpoints.py: class TestEndpoints, parametrised over the three method names, asserting EndpointScanner(ROOT).&lt;rule>() == [] (ROOT from tests.conventions.helpers).

### <a id="k15"></a>K15: EntityOperationScanner: the D578 operation traits

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K05](#k05) | [K20](#k20), [K23](#k23), [K27](#k27), [K35](#k35), [K37](#k37), [K65](#k65), [K66](#k66), [K67](#k67) |

**Files** (only this task may change them in its wave):

- `tests/conventions/entities/operations/entity_operation_scanner.py`

**Done when:** `uv run pytest tests/conventions/entities/operations/test_entity_operation_scanner.py -n 2` passes and `uv run ruff check tests/conventions/entities/operations` passes.

**Brief:**

Write tests/conventions/entities/operations/entity_operation_scanner.py to the interface of this task, so that test_entity_operation_scanner.py passes (acceptance criteria 12 to 14 of docs/tickets/T1.44/TICKET.md). The sources are D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md, 'Choice'), the layout of D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) and the file names of D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md). Find service and repository classes by their class name and their layer folder, never by file name, and import no pending list. One class, ClassVars, the banners, Google docstrings with only sections after the summary, no Any or object annotation, no | union. If test_entity_operations.py fails on the repository, report the offenders in your result for the sweep task of their package (K27 devops, K35 platform, K37 the shared entities library) rather than changing its code.

Interface (the tests and the code meet on it): Module tests/conventions/entities/operations/entity_operation_scanner.py (no base class):

class EntityOperationScanner:
    SERVICE_OPERATIONS: ClassVar[Tuple[str, ...]] = ("create", "get", "update", "delete", "list")
    REPOSITORY_OPERATIONS: ClassVar[Tuple[str, ...]] = ("create", "read", "update", "delete", "list")
    UNSUPPORTED_HELPER: ClassVar[str] = "_unsupported"
    RAISING_HELPER: ClassVar[str] = "_not_supported"
    UNSUPPORTED_ERROR: ClassVar[str] = "SEOperationNotSupportedError"
    def __init__(self, root: Path) -> None
    def sync_operations(self) -> List[str]
    def misnamed_reads(self) -> List[str]
    def raising_unsupported_helpers(self) -> List[str]
    def unsupported_bodies(self) -> List[str]

- Service classes: every module-level class whose name ends in `Service` in a module under src/&lt;pkg>/service/ of every service found by tests.conventions.helpers.service_folders(root) (D579 names the file after its entity: service/&lt;entity>/&lt;entity>.py), and every class named BaseService in a src folder of tests.conventions.helpers.source_folders(root). Repository classes: every module-level class whose name ends in `Repository` in a module under src/&lt;pkg>/storage/ of those services, and every class named BaseRepository. File names are never used to find them.
- sync_operations: an operation of SERVICE_OPERATIONS in a service class, or of REPOSITORY_OPERATIONS in a repository class, written `def`.
- misnamed_reads: a service class with a method `read`, a repository class with a method `get`.
- raising_unsupported_helpers: a method named UNSUPPORTED_HELPER, in any class of any src folder, that holds a `raise` or has no `return <value>`.
- unsupported_bodies: an operation that raises UNSUPPORTED_ERROR or calls self._unsupported and whose body is not exactly an optional docstring then `raise self._unsupported("<its own name>")`; and every call of a method named RAISING_HELPER.
- Each method returns one text per offender, "&lt;path relative to root>:&lt;line> &lt;reason>", sorted; [] when clean. Nothing is raised.

Module tests/conventions/entities/operations/test_entity_operations.py: class TestEntityOperations, parametrised over the four method names, asserting EntityOperationScanner(ROOT).&lt;rule>() == [].

### <a id="k16"></a>K16: EntityWiringScanner: the D578 wiring traits

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K06](#k06) | [K20](#k20), [K23](#k23), [K27](#k27), [K35](#k35), [K37](#k37), [K65](#k65), [K66](#k66), [K67](#k67), [K41](#k41), [K83](#k83) |

**Files** (only this task may change them in its wave):

- `tests/conventions/entities/wiring/entity_wiring_scanner.py`

**Done when:** `uv run pytest tests/conventions/entities/wiring/test_entity_wiring_scanner.py -n 2` passes and `uv run ruff check tests/conventions/entities/wiring` passes.

**Brief:**

Write tests/conventions/entities/wiring/entity_wiring_scanner.py to the interface of this task, so that test_entity_wiring_scanner.py passes (acceptance criteria 15 to 18 of docs/tickets/T1.44/TICKET.md). The sources are D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md, 'Choice' and 'Consequences'), the layout of D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) and the file names of D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md). Find entity classes by their class name and their layer folder, never by file name, with no pending list. One class, ClassVars, the banners, Google docstrings with only sections after the summary, no Any or object annotation, no | union. Read the Notes: section of a class docstring with inspect.cleandoc. If test_entity_wiring.py fails on the repository, report the offenders in your result for the sweep task of their package (K27, K35, K37, K40 or K41) rather than changing its code.

Interface (the tests and the code meet on it): Module tests/conventions/entities/wiring/entity_wiring_scanner.py (no base class):

class EntityWiringScanner:
    SERVICE_OPERATIONS: ClassVar[Tuple[str, ...]] = ("create", "get", "update", "delete", "list")
    REPOSITORY_OPERATIONS: ClassVar[Tuple[str, ...]] = ("create", "read", "update", "delete", "list")
    LOGGER_PARAMETER: ClassVar[str] = "logger"
    LOGGER_ANNOTATION: ClassVar[str] = "Optional[Logger]"
    FORBIDDEN_ATTRIBUTE: ClassVar[str] = "repository"
    REPOSITORY_SUFFIX: ClassVar[str] = "Repository"
    UNSUPPORTED_TESTS: ClassVar[str] = "test_unsupported_operations.py"
    def __init__(self, root: Path) -> None
    def constructors_without_logger(self) -> List[str]
    def repositories_not_injected(self) -> List[str]
    def notes_missing_operations(self) -> List[str]
    def missing_unsupported_tests(self) -> List[str]

- Entity classes: every module-level class whose name ends in `Service` in a module under src/&lt;pkg>/service/, and every module-level class whose name ends in `Repository` in a module under src/&lt;pkg>/storage/, of every service found by tests.conventions.helpers.service_folders(root) (D579 files: service/&lt;entity>/&lt;entity>.py, storage/&lt;entity>/&lt;entity>.py). File names are never used to find them.
- constructors_without_logger: an entity class without its own __init__, or whose last parameter is not `logger` annotated Optional[Logger] with default None; and every class named BaseService or BaseRepository in a src folder (tests.conventions.helpers.source_folders(root)) that defines __init__.
- repositories_not_injected: in a service class, an attribute named FORBIDDEN_ATTRIBUTE; and a call of a name ending in REPOSITORY_SUFFIX that is not the fallback of `self.<attr> = <param> if <param> else <X>Repository(...)` in __init__, where &lt;param> is a parameter annotated Optional[&lt;X>Repository] with default None.
- notes_missing_operations: an entity class whose docstring's Notes: section does not name, as ``<name>``, each of its unsupported operations (an operation whose body is `raise self._unsupported(...)`) and, for a service, each public method beyond SERVICE_OPERATIONS.
- missing_unsupported_tests: an entity class with at least one unsupported operation and no UNSUPPORTED_TESTS file, under &lt;service>/tests/ in the folder that mirrors the class's module folder (tests/service/&lt;entity>/ for service/&lt;entity>/&lt;entity>.py, tests/storage/&lt;entity>/ for storage/&lt;entity>/&lt;entity>.py) or one of its sub-folders, that holds both `pytest.mark.parametrize` and `SEOperationNotSupportedError`.
- Each method returns one text per offender, "&lt;path relative to root>:&lt;line> &lt;reason>", sorted; [] when clean. Nothing is raised.

Module tests/conventions/entities/wiring/test_entity_wiring.py: class TestEntityWiring, parametrised over the four method names, asserting EntityWiringScanner(ROOT).&lt;rule>() == [].

### <a id="k18"></a>K18: The typed JSON alias of erp_harness and erp_ci

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K10](#k10) | [K24](#k24), [K25](#k25), [K26](#k26), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33), [K54](#k54), [K39](#k39), [K42](#k42) |

**Files** (only this task may change them in its wave):

- `.claude/scripts/erp_harness/models/__init__.py`
- `.claude/scripts/erp_harness/models/json_types.py`
- `.github/scripts/erp_ci/models/__init__.py`
- `.github/scripts/erp_ci/models/json_types.py`

**Done when:** `uv run pytest tests/harness/json_types tests/ci/json_types -n 2` passes and `uv run ruff check .claude/scripts/erp_harness/models .github/scripts/erp_ci/models` passes.

**Brief:**

Create the typed JSON alias that D577 asks for in the harness (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md, 'Consequences': the harness gets its own typed JSON alias in erp_harness and erp_ci, defined as a class attribute rather than at module level). Write two modules to the interface of this task, one class each. Use PEP 695 `type` statements in the class body and the standard library only. Give the class a Google docstring, a summary then only Attributes: and Notes:, and the file no module docstring (AGENT.md 'Harness code'). Check that `uv run mypy` accepts a function annotated with JsonTypes.Value and JsonTypes.Object: write a scratch check in your own scratch folder, then remove it. The sweep tasks use this interface, so if mypy refuses the class-scoped recursive alias, stop and report it in blocked_by with the mypy message rather than choosing another shape.

Interface (the tests and the code meet on it): Module .claude/scripts/erp_harness/models/json_types.py (with .claude/scripts/erp_harness/models/__init__.py), and the same in .github/scripts/erp_ci/models/json_types.py (with .github/scripts/erp_ci/models/__init__.py):

class JsonTypes:
    """The typed JSON of the harness (D577). ..."""
    type Value = Union[None, bool, int, float, str, List[Value], Dict[str, Value]]
    type Object = Dict[str, JsonTypes.Value]

- Callers write JsonTypes.Value for any JSON value and JsonTypes.Object for a JSON object, in place of Any, object and Dict[str, object].
- No code at module level; standard library only.

### <a id="k19"></a>K19: Remove the transition lists from tests/conventions/, add the forced and entity-named lists

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K12](#k12) | [K21](#k21), [K47](#k47), [K56](#k56), [K20](#k20), [K23](#k23), [K27](#k27), [K34](#k34), [K35](#k35), [K37](#k37), [K38](#k38), [K65](#k65), [K66](#k66), [K67](#k67), [K42](#k42) |

**Files** (only this task may change them in its wave):

- `tests/conventions/helpers.py`
- `tests/conventions/shapes/shape_scanner.py`
- `tests/conventions/entities/entity_layer_scanner.py`
- `tests/conventions/shared_names/shared_name_scanner.py`
- `tests/conventions/exceptions/exception_scanner.py`

**Done when:** `uv run pytest tests/conventions/layouts tests/conventions/scanner tests/conventions/shapes/test_shape_scanner.py tests/conventions/entities/test_entity_layer_scanner.py tests/conventions/exceptions/test_exception_scanner.py tests/conventions/shared_names/test_shared_name_scanner.py -n 2` passes and `grep -rn 'LAYOUT_PENDING\|SHAPES_PENDING\|ENTITY_LAYERS_PENDING' tests/` prints nothing.

**Brief:**

End the transition of D576 in tests/conventions/ (acceptance criteria 1, 11, 19 and 21 of docs/tickets/T1.44/TICKET.md). The sources are D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consequences': T1.44 removes the list and the support of the old layout), D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md: devops leaves ENTITY_LAYERS_PENDING, so that the layer rules of T1.39 judge it), D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md) and D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md).
- In tests/conventions/helpers.py, remove SERVICES_FOLDER, LAYOUT_PENDING, SHAPES_PENDING, ENTITY_LAYERS_PENDING and the functions layout_pending, shapes_pending and layout_converted.
- Drop "services" from BACKEND_NON_SERVICE_FOLDERS, and the globs of `backend/services/*/src` and `backend/services/*/tests` (now `backend/*/src` and `backend/*/tests`) from SOURCE_GLOBS and TEST_GLOBS. service_folders reads only backend/&lt;name>/ holding a Dockerfile.
- Rewrite the comments and docstrings of the file, each detail under Notes:.
- Add FORCED_ANNOTATIONS. Find with grep every signature of backend/, plugins/, sdk/, tests/ and the harness that Python or a third-party base forces to name object or Any (__eq__, __ne__, the __exit__ of a context manager, a pydantic or logging override...). List each function name once, with a comment naming who forces it, and only what cannot be written otherwise.
- Add ENTITY_NAMED_FILES with exactly the four entries of the interface.
- Make EntityLayerScanner find the entity files under their D579 names.
- Update the four scanners so that they judge every package with no pending list, with the same public methods.
The renames of K48 and K49 run in the same wave, so the whole-repository rules (test_entity_layers.py and the like) may still fail on the old names or on devops's shape: list those failures in your result for their owners (K27, K35, K37) and never work around them. Write to the interface of this task.

Interface (the tests and the code meet on it): tests/conventions/helpers.py after the change:
- Removed: SERVICES_FOLDER (the D438 folder of `backend/services/<service>`, now `backend/<service>`), LAYOUT_PENDING, SHAPES_PENDING, ENTITY_LAYERS_PENDING, layout_pending(), shapes_pending(), layout_converted(); the globs of `backend/services/*/src` and `backend/services/*/tests` (now `backend/*/src` and `backend/*/tests`) left out of SOURCE_GLOBS and TEST_GLOBS.
- BACKEND_NON_SERVICE_FOLDERS: FrozenSet[str] = frozenset({"models", "shared"}).
- Kept with the same signatures: ROOT, BACKEND_FOLDER, SERVICE_MARKER, PACKAGE_GLOBS, SOURCE_GLOBS, TEST_GLOBS, SHARED_MODELS_SOURCE, SHARED_LIBRARY_SOURCE_GLOB, PLUGIN_AND_SDK_SOURCE_GLOBS, SHARED_MODELS_PACKAGE, ALLOWED_IMPORTS, CLOSED_SERVICES, OPEN_SERVICE_LAYERS, PYDANTIC_BASES, THIRD_PARTY_ATTRIBUTES, RUNNABLE_BASES, ROUTER_NAME, ROUTER_CLASS, DEPENDENCIES_FILE, METHOD_BANNERS, FRONTEND_FOLDER, NPM_SCOPE, FOLDER_LIMIT, FOLDER_LIMIT_IGNORES, SKIPPED_FOLDERS, service_folders(root: Path) -> List[Path] (only the folders backend/&lt;name>/ holding a Dockerfile, models and shared and hidden or _ folders left out), service_source_folders(root: Path) -> List[Path], package_folders(root: Path) -> List[Path], source_folders(root: Path) -> List[Path], package_test_folders(root: Path) -> List[Path], distribution_name(package_folder: Path) -> Optional[str], closed_service(package_folder: Path) -> bool.
- Added: FORCED_ANNOTATIONS: FrozenSet[str], the names of the functions whose signature Python or a third-party base forces to name Any or object, one per line with a comment naming who forces it.
- Added: ENTITY_NAMED_FILES: Dict[str, str], each file of backend/, plugins/ or sdk/ named after an entity whose own name ends in _service, _repository, _store, _response or _request (D579), its path relative to the root (POSIX) to the entity's class name, exactly: {"backend/devops/src/erp_devops/models/requests/bug_or_feature_request.py": "BugOrFeatureRequest", "backend/devops/tests/models/requests/test_bug_or_feature_request.py": "BugOrFeatureRequest", "backend/models/src/erp_models/testing/stand_in/stand_in_request.py": "StandInRequest", "backend/models/tests/testing/stand_in/test_stand_in_request.py": "StandInRequest"}.
- EntityLayerScanner (tests/conventions/entities/entity_layer_scanner.py) keeps its public methods and signatures and finds the entity files under their D579 names: service/&lt;entity>/&lt;entity>.py holds &lt;Entity>Service and storage/&lt;entity>/&lt;entity>.py holds &lt;Entity>Repository; a file still named &lt;entity>_service.py or &lt;entity>_repository.py is no entity file.
- The shape, exception and shared-name scanners keep their public methods and signatures and judge every package, with no pending list.

### <a id="k48"></a>K48: Rename the devops files named after their layer (D579), with move_modules.py

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K46](#k46) | [K17](#k17), [K20](#k20), [K27](#k27), [K65](#k65), [K66](#k66), [K67](#k67), [K40](#k40), [K42](#k42), [K57](#k57), [K36](#k36) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/`
- `backend/devops/tests/`
- `backend/devops/pyproject.toml`
- `docs/tickets/T1.44/tests-evidences/renames-devops.yaml`

**Done when:** `find backend/devops -name '*.py' | grep -E '_(service|repository|store|response|request)\.py$'` prints only the two bug_or_feature_request files; `python3 .claude/scripts/layout/move_modules.py docs/tickets/T1.44/tests-evidences/renames-devops.yaml --check` exits 0; `uv run --package devops pytest backend/devops/tests -n 2` passes; `uv run mypy backend/devops/src` passes. `git ls-files -co --exclude-standard backend/devops | grep -E '(^|/)(test_)?agent_'` prints nothing.

**Brief:**

Apply D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md) to the closed devops service (acceptance criteria 22 and 23 of docs/tickets/T1.44/TICKET.md). Every Python file of backend/devops whose name ends in _service, _repository, _store, _response or _request drops the suffix, and nothing else of its name changes. Each class keeps its name and its suffix. Each test file and each test folder named after a source file follows it.
1. Write docs/tickets/T1.44/tests-evidences/renames-devops.yaml in the format of ModuleMovePlanReader (`moves:` then a list of `{from: <path>, to: <path>}`, paths relative to the root, folders allowed). It holds the table of the interface of this task, plus every other file of backend/devops that ends in one of the five suffixes when you start (T1.12's audit, rights and runs files once that ticket is done), named the same way.
2. Run `python3 .claude/scripts/layout/move_modules.py docs/tickets/T1.44/tests-evidences/renames-devops.yaml --check`, then without --check. This is the T1.42 codemod: it moves the files and rewrites every import.
3. Check with grep that no import, `tests.` helper import or string path of backend/devops still names an old module, and fix the ones the codemod missed inside backend/devops.
Rules:
- The codemod may change a file outside backend/devops. Revert that change and list the file, with the rewrite it needs, in your result: the task that owns that folder applies it.
- A file that would take a name already used in its folder must not get another name you choose, since D579 says the owner decides. The plan's answer for the three devops collisions is in the interface.
- devops already runs pytest with --import-mode=importlib. Keep it in backend/devops/pyproject.toml, and change nothing else there.
- Change no code beyond the imports and the paths.
- Do not run move_modules.py on anything but this plan.
The class shapes of D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md) and the layout of D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) are left to K27 and K40.

Interface (the tests and the code meet on it): Renames of backend/devops (D579), each a move of docs/tickets/T1.44/tests-evidences/renames-devops.yaml (`moves: [{from, to}]`), classes unchanged:
src/erp_devops/service/configuration/configuration_service.py -> src/erp_devops/service/configuration/configuration.py (ConfigurationService)
src/erp_devops/service/health/health_service.py -> src/erp_devops/service/health/health.py (HealthService)
src/erp_devops/service/log/log_service.py -> src/erp_devops/service/log/log.py (LogService)
src/erp_devops/service/request/request_service.py -> src/erp_devops/service/request/request.py (RequestService)
src/erp_devops/service/ticket_draft/ticket_draft_service.py -> src/erp_devops/service/ticket_draft/ticket_draft.py (TicketDraftService)
src/erp_devops/service/triage/triage_service.py -> src/erp_devops/service/triage/triage.py (TriageService)
src/erp_devops/service/user_feature/user_feature_service.py -> src/erp_devops/service/user_feature/user_feature.py (UserFeatureService)
src/erp_devops/service/user_ticket/user_ticket_service.py -> src/erp_devops/service/user_ticket/user_ticket.py (UserTicketService)
src/erp_devops/storage/configuration/configuration_repository.py -> src/erp_devops/storage/configuration/configuration.py (ConfigurationRepository)
src/erp_devops/storage/request/request_repository.py -> src/erp_devops/storage/request/request.py (RequestRepository)
src/erp_devops/storage/user_ticket/user_ticket_repository.py -> src/erp_devops/storage/user_ticket/user_ticket.py (UserTicketRepository)
src/erp_devops/storage/vulnerability/vulnerability_repository.py -> src/erp_devops/storage/vulnerability/vulnerability.py (VulnerabilityRepository)
src/erp_devops/entities/base_service.py -> src/erp_devops/entities/services/base.py (BaseService; collision answer proposed to the owner)
src/erp_devops/entities/base_repository.py -> src/erp_devops/entities/repositories/base.py (BaseRepository; same)
tests/entities/test_base_service.py -> tests/entities/services/test_base.py
tests/entities/sample_service.py -> tests/entities/services/sample.py
tests/entities/test_base_repository.py -> tests/entities/repositories/test_base.py
tests/entities/sample_repository.py -> tests/entities/repositories/sample.py
tests/service/configuration/test_configuration_service.py -> tests/service/configuration/test_configuration.py
tests/service/health/test_health_service.py -> tests/service/health/test_health.py
tests/service/log/test_log_service.py -> tests/service/log/test_log.py
tests/service/ticket_draft/test_ticket_draft_service.py -> tests/service/ticket_draft/test_ticket_draft.py
tests/service/user_feature/test_user_feature_service.py -> tests/service/user_feature/test_user_feature.py
tests/storage/configuration/test_configuration_repository.py -> tests/storage/configuration/test_configuration.py
tests/service/request/request_service/ -> tests/service/request/request/ (its files named after request_service follow)
tests/service/triage/triage_service/ -> tests/service/triage/triage/
tests/service/user_ticket/user_ticket_service/ -> tests/service/user_ticket/user_ticket/
tests/storage/request/request_repository/ -> tests/storage/request/request/
tests/storage/user_ticket/user_ticket_repository/ -> tests/storage/user_ticket/user_ticket/
tests/support/stand_in/stand_in_request.py -> tests/support/stand_in/stand_in.py
(all paths under backend/devops/; kept: src/erp_devops/models/requests/bug_or_feature_request.py and tests/models/requests/test_bug_or_feature_request.py, listed in ENTITY_NAMED_FILES; every other suffixed file found at start follows the same rule.)
Dotted modules follow the paths: erp_devops.service.request.request_service -> erp_devops.service.request.request, erp_devops.entities.base_service -> erp_devops.entities.services.base, tests.service.request.request_service.&lt;x> -> tests.service.request.request.&lt;x>, and so on. Also, on top of the D579 renames (plan change asked by the person on 2026-12-01): every file and folder of backend/devops (src/ and tests/) whose name starts with `agent_`, the DevOps agents' runs, reads, writes and rights with their exceptions, routers, services and repositories, gets the prefix `devops_agent_` instead (e.g. `agent_run` → `devops_agent_run`, `agent_right` → `devops_agent_right`), and each test file or folder follows its source (`test_agent_*` → `test_devops_agent_*`). Rename with move_modules.py so every import follows, list each move in renames-devops.yaml, and keep the class names (D579 keeps them). After the renames, `git ls-files backend/devops | grep -E '(^|/)(test_)?agent_'` prints nothing.

### <a id="k49"></a>K49: Rename the open product's files named after their layer (D579), with move_modules.py

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K46](#k46) | [K17](#k17), [K20](#k20), [K34](#k34), [K35](#k35), [K37](#k37), [K38](#k38), [K41](#k41), [K42](#k42), [K58](#k58), [K36](#k36) |

**Files** (only this task may change them in its wave):

- `backend/platform/src/erp_platform/`
- `backend/platform/tests/`
- `backend/shared/config/src/`
- `backend/shared/config/tests/`
- `backend/shared/context/src/`
- `backend/shared/context/tests/`
- `backend/shared/country-rules/src/`
- `backend/shared/country-rules/tests/`
- `backend/shared/entities/src/`
- `backend/shared/entities/tests/`
- `backend/shared/entities/pyproject.toml`
- `backend/shared/country-rules/pyproject.toml`
- `backend/shared/lifecycle/src/`
- `backend/shared/lifecycle/tests/`
- `backend/shared/logging/src/`
- `backend/shared/logging/tests/`
- `backend/shared/metering/src/`
- `backend/shared/metering/tests/`
- `backend/shared/outbox/src/`
- `backend/shared/outbox/tests/`
- `backend/shared/testing/src/`
- `backend/shared/testing/tests/`
- `docs/tickets/T1.44/tests-evidences/renames-open.yaml`

**Done when:** `find backend/models backend/shared backend/platform plugins sdk -name '*.py' | grep -E '_(service|repository|store|response|request)\.py$'` prints only the two stand_in_request files of backend/models; `python3 .claude/scripts/layout/move_modules.py docs/tickets/T1.44/tests-evidences/renames-open.yaml --check` exits 0; `uv run --package <name> pytest <folder>/tests -n 2` passes for platform, erp-context, erp-country-rules, erp-entities, erp-metering and erp-outbox; `uv run mypy backend/platform/src backend/shared/*/src` passes.

**Brief:**

Apply D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md) to the open product: backend/platform, backend/shared and backend/models (acceptance criteria 22 and 23 of docs/tickets/T1.44/TICKET.md). plugins/ and sdk/ hold no such file. Every Python file whose name ends in _service, _repository, _store, _response or _request drops the suffix, and nothing else of its name changes. Each class keeps its name and its suffix. Each test file and each test folder named after a source file follows it.
1. Write docs/tickets/T1.44/tests-evidences/renames-open.yaml in the format of ModuleMovePlanReader (`moves:` then a list of `{from: <path>, to: <path>}`, paths relative to the root). It holds the table of the interface of this task, plus any other suffixed file of these packages found when you start, named the same way.
2. Run `python3 .claude/scripts/layout/move_modules.py docs/tickets/T1.44/tests-evidences/renames-open.yaml --check`, then without --check. This is the T1.42 codemod: it moves the files and rewrites every import, across packages too (erp_entities' bases are imported by platform and the shared libraries).
3. Check with grep that no import, `tests.` helper import or string path of these packages still names an old module.
Rules:
- The codemod may change a file outside your folders. Revert that change and list the file, with the rewrite it needs, in your result for the task that owns it.
- A file that would take a name already used in its folder (none is expected) must not get another name you choose: stop and report it, since D579 says the owner decides.
- When two test files of one package end up with the same name (erp-entities: tests/service/test_base.py and tests/storage/test_base.py; erp-country-rules if tests/models/packs/test_country_pack.py still exists), set pytest's --import-mode=importlib in that package's pyproject.toml, as devops, platform and erp-context already do (D579).
- Change no code beyond the imports and the paths.
The docstrings, typing and D578 shape (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md) are left to K34, K35, K37, K38 and K41. The layout is D576's (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md).

Interface (the tests and the code meet on it): Renames of the open product (D579), each a move of docs/tickets/T1.44/tests-evidences/renames-open.yaml (`moves: [{from, to}]`), classes unchanged:
backend/shared/entities/src/erp_entities/service/base_service.py -> backend/shared/entities/src/erp_entities/service/base.py (BaseService)
backend/shared/entities/src/erp_entities/storage/base_repository.py -> backend/shared/entities/src/erp_entities/storage/base.py (BaseRepository)
backend/shared/entities/tests/service/test_base_service.py -> backend/shared/entities/tests/service/test_base.py
backend/shared/entities/tests/service/note_service.py -> backend/shared/entities/tests/service/note.py
backend/shared/entities/tests/service/settings_service.py -> backend/shared/entities/tests/service/settings.py
backend/shared/entities/tests/storage/test_base_repository.py -> backend/shared/entities/tests/storage/test_base.py
backend/shared/entities/tests/storage/note_repository.py -> backend/shared/entities/tests/storage/note.py
backend/shared/context/src/erp_context/api/problems/problem_response.py -> backend/shared/context/src/erp_context/api/problems/problem.py (ProblemResponse)
backend/shared/context/src/erp_context/service/context/company_context_service.py -> backend/shared/context/src/erp_context/service/context/company_context.py (CompanyContextService)
backend/shared/context/src/erp_context/service/rights/rights_service.py -> backend/shared/context/src/erp_context/service/rights/rights.py (RightsService)
backend/shared/context/src/erp_context/storage/context/request_context_store.py -> backend/shared/context/src/erp_context/storage/context/request_context.py (RequestContextStore)
backend/shared/context/tests/api/problems/test_problem_response.py -> backend/shared/context/tests/api/problems/test_problem.py
backend/shared/context/tests/service/context/test_company_context_service.py -> backend/shared/context/tests/service/context/test_company_context.py
backend/shared/context/tests/service/rights/test_rights_service.py -> backend/shared/context/tests/service/rights/test_rights.py
backend/shared/context/tests/storage/context/test_request_context_store.py -> backend/shared/context/tests/storage/context/test_request_context.py
backend/shared/country-rules/src/erp_country_rules/storage/packs/country_pack_repository.py -> backend/shared/country-rules/src/erp_country_rules/storage/packs/country_pack.py (CountryPackRepository)
backend/shared/country-rules/tests/storage/packs/test_country_pack_repository.py -> backend/shared/country-rules/tests/storage/packs/test_country_pack.py
backend/shared/metering/src/erp_metering/storage/servers/metering_server_repository.py -> backend/shared/metering/src/erp_metering/storage/servers/metering_server.py (MeteringServerRepository)
backend/shared/metering/tests/storage/servers/test_metering_server_repository.py -> backend/shared/metering/tests/storage/servers/test_metering_server.py
backend/shared/outbox/src/erp_outbox/storage/outbox_store.py -> backend/shared/outbox/src/erp_outbox/storage/outbox.py (OutboxStore)
backend/shared/outbox/src/erp_outbox/storage/sqlite/sqlite_outbox_store.py -> backend/shared/outbox/src/erp_outbox/storage/sqlite/sqlite_outbox.py (SqliteOutboxStore)
backend/shared/outbox/tests/storage/sqlite/test_sqlite_outbox_store.py -> backend/shared/outbox/tests/storage/sqlite/test_sqlite_outbox.py
backend/shared/outbox/tests/service/relay/unmarkable_store.py -> backend/shared/outbox/tests/service/relay/unmarkable.py
backend/platform/src/erp_platform/service/contracts/contract_service.py -> backend/platform/src/erp_platform/service/contracts/contract.py (ContractService)
backend/platform/src/erp_platform/service/health/health_service.py -> backend/platform/src/erp_platform/service/health/health.py (HealthService)
backend/platform/src/erp_platform/service/problems/problem_service.py -> backend/platform/src/erp_platform/service/problems/problem.py (ProblemService)
backend/platform/src/erp_platform/storage/catalogs/error_code_repository.py -> backend/platform/src/erp_platform/storage/catalogs/error_code.py (ErrorCodeRepository)
backend/platform/src/erp_platform/storage/contracts/open_api_document_repository.py -> backend/platform/src/erp_platform/storage/contracts/open_api_document.py (OpenApiDocumentRepository)
backend/platform/tests/service/contracts/contract_service/ -> backend/platform/tests/service/contracts/contract/ (test_contract_service.py inside -> test_contract.py)
backend/platform/tests/service/health/test_health_service.py -> backend/platform/tests/service/health/test_health.py
backend/platform/tests/service/problems/test_problem_service.py -> backend/platform/tests/service/problems/test_problem.py
backend/platform/tests/storage/catalogs/test_error_code_repository.py -> backend/platform/tests/storage/catalogs/test_error_code.py
backend/platform/tests/storage/contracts/test_open_api_document_repository.py -> backend/platform/tests/storage/contracts/test_open_api_document.py
Kept (ENTITY_NAMED_FILES): backend/models/src/erp_models/testing/stand_in/stand_in_request.py and backend/models/tests/testing/stand_in/test_stand_in_request.py.
Dotted modules follow the paths: erp_entities.service.base_service -> erp_entities.service.base, erp_entities.storage.base_repository -> erp_entities.storage.base, erp_outbox.storage.outbox_store -> erp_outbox.storage.outbox, erp_context.api.problems.problem_response -> erp_context.api.problems.problem, and so on.

### <a id="k51"></a>K51: Logger argument scanner

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K50](#k50) | [K23](#k23), [K27](#k27), [K37](#k37), [K38](#k38), [K65](#k65), [K66](#k66), [K67](#k67), [K83](#k83) |

**Files** (only this task may change them in its wave):

- `tests/conventions/loggers/logger_argument_scanner.py`

**Done when:** `uv run pytest tests/conventions/loggers/test_logger_argument_scanner.py -n 2` passes and `uv run ruff check tests/conventions/loggers` passes.

**Brief:**

Ticket T1.44 (docs/tickets/T1.44/TICKET.md), plan change asked by the person on 2026-12-01. Implement the scanner the tests of K50 are written against, with the standard library only (ast), in the shape of the other scanners of tests/conventions/ (e.g. tests/conventions/endpoints/endpoint_scanner.py). Do not change any product file: the breaches it finds on the repository are fixed by K27, K37 and K38. Module tests/conventions/loggers/logger_argument_scanner.py (no base class):

class LoggerArgumentScanner:
    ASSIGNMENT: ClassVar[str] = "self.logger = logger if logger else getLogger(__name__)"
    ANNOTATION: ClassVar[str] = "Optional[Logger]"
    def __init__(self, root: Path) -> None
    def breaches(self) -> List[str]

- It reads every Python file under src/ of the packages of backend/ (services, backend/shared/*, backend/models excluded since models never log), plugins/*/src and sdk/src, skipping any models/ package.
- A class logs when its body reads self.logger. Each breach is one string "&lt;path>:&lt;line> &lt;Class>: &lt;reason>", sorted, for:
  1. a logging class whose __init__ does not take logger as its LAST parameter;
  2. a logger parameter not annotated exactly Optional[Logger] or whose default is not None;
  3. an __init__ that neither assigns self.logger with exactly ASSIGNMENT nor passes logger as the last argument of super().__init__(...);
  4. a logging class with no __init__ of its own that no scanned class subclasses (a base class with no __init__ is allowed only when every scanned subclass that logs satisfies 1 to 3).

### <a id="k53"></a>K53: InternalHelperScanner

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K52](#k52) | [K23](#k23), [K27](#k27), [K34](#k34), [K37](#k37), [K38](#k38), [K65](#k65), [K66](#k66), [K67](#k67), [K40](#k40), [K41](#k41) |

**Files** (only this task may change them in its wave):

- `tests/conventions/banners/internal_helper_scanner.py`

**Done when:** `uv run pytest tests/conventions/banners/test_internal_helper_scanner.py -n 2` passes; test_internal_helpers.py runs and lists the breaches that K27, K34, K37, K38, K40 and K41 then fix.

**Brief:**

Plan change approved by the person on 2026-12-01 (criterion 28): every method under a class's "Internal Helpers Methods" banner starts with an underscore (`_collect`, never `collect`), as in backend/devops/src/erp_devops/service/masking/masker.py, which breaks it today. Implement the scanner the K52 tests drive, with ast (no regex on code), in the shape of tests/conventions/loggers/logger_argument_scanner.py: one class, ClassVars in UPPER_CASE, a Google docstring on the class and every method, no `|` unions, sync methods before async ones. Interface: Module tests/conventions/banners/internal_helper_scanner.py (no base class):

class InternalHelperScanner:
    BANNER: ClassVar[str] = "Internal Helpers Methods"
    PUBLIC_BANNER: ClassVar[str] = "Publicly Exposed Methods"
    def __init__(self, root: Path) -> None
    def breaches(self) -> List[str]

breaches() returns one 'path:line Class.method' per method (def or async def) declared after a class's 'Internal Helpers Methods' banner comment and before its 'Publicly Exposed Methods' banner (or the end of the class) whose name does not start with '_', sorted, for every Python file of backend/, plugins/, sdk/, tests/ and the harness (.claude/scripts, .claude/hooks, .claude/skills/*/scripts, .github/scripts), virtual environments and node_modules left out. A Pydantic validator (@field_validator, @model_validator) under that banner is a breach too: it is fixed by moving it above the banners, where AGENT.md's File shape puts validators, not by renaming it.

### <a id="k69"></a>K69: DocstringCompletenessScanner: Args, Returns and Raises

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K68](#k68) | [K27](#k27), [K37](#k37), [K65](#k65), [K66](#k66), [K67](#k67), [K62](#k62), [K70](#k70), [K71](#k71), [K72](#k72) |

**Files** (only this task may change them in its wave):

- `tests/conventions/docstrings/completeness/docstring_completeness_scanner.py`

**Done when:** `uv run pytest tests/conventions/docstrings/completeness/test_docstring_completeness_scanner.py -n 2` passes; `uv run ruff check tests/conventions` and `uv run mypy` on the file pass.

**Brief:**

Write DocstringCompletenessScanner to the interface of K68, reusing the file discovery of DocstringSectionScanner (tests/conventions/docstrings/docstring_section_scanner.py) rather than copying it. Follow AGENT.md like the other scanners of tests/conventions/. Do not fix the offenders: K27, K65, K66, K67, K37, K70, K71 and K72 do. (plan change approved by the person, 2026-12-02)

### <a id="k17"></a>K17: Remove the old layout and the layout codemods from the harness

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K07](#k07), [K08](#k08), [K09](#k09), [K48](#k48), [K49](#k49) | [K20](#k20), [K22](#k22), [K39](#k39), [K72](#k72) |

**Files** (only this task may change them in its wave):

- `.claude/scripts/erp_harness/layout/backend_layout.py`
- `.claude/scripts/erp_harness/layout/derived_files.py`
- `.claude/scripts/erp_harness/layout/model_importer_areas.py`
- `.claude/scripts/erp_harness/layout/ci_selection.py`
- `.claude/scripts/erp_harness/layout/paths/retired_lines.py`
- `.claude/scripts/erp_harness/layout/commands/__init__.py`
- `.claude/scripts/erp_harness/layout/commands/move_services_command.py`
- `.claude/scripts/erp_harness/layout/commands/move_modules_command.py`
- `.claude/scripts/erp_harness/layout/moves/`
- `.claude/scripts/erp_harness/layout/shapes/`
- `.claude/scripts/erp_harness/layout/models/`
- `.claude/scripts/layout/move_services.py`
- `.claude/scripts/layout/move_modules.py`
- `.claude/scripts/layout/shape_codemod.py`
- `.claude/rules/enforcement.json`
- `.claude/hooks/layer-checks.json`

**Done when:** `uv run pytest tests/harness/layout tests/harness/check_touched tests/harness/checks tests/harness/tickets tests/harness/roadmap_gantt tests/layout -n 2` passes, one folder at a time; `python3 .claude/scripts/tickets/tickets.py check T1.44` runs; `grep -rn 'move_services\|shape_codemod\|move_modules' .claude/scripts .claude/hooks .claude/rules .github` prints nothing.

**Brief:**

Remove the support of the old layout and the layout codemods from the harness (acceptance criteria 2 and 6 of docs/tickets/T1.44/TICKET.md). The sources are D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consequences'), TKT-27, the single target tree of docs/technical/architecture/repository-layout.md, and D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md). D579 has the codemods removed only after the renames, which is why this task depends on K48 and K49.
- BackendLayout reads the D576 layout only, to the interface of this task.
- Delete the codemods of T1.37, T1.38 and T1.42: the modules and command files listed in the interface, and the layout/models/ package if nothing is left in it. First grep .claude/ and .github/ for every import of them, and stop with blocked_by if a module outside these files imports one.
- Drop from .claude/rules/enforcement.json and .claude/hooks/layer-checks.json every entry naming the old services folder of `backend/services/<service>` (now `backend/<service>`) or a removed command.
- Bring every remaining file of erp_harness/layout/ to the D576 docstring rule (only Google sections after the summary line, every detail under Notes:), except paths/repository_paths.py, which belongs to K22. Bring them to D577 too (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object annotation; use erp_harness.models.json_types.JsonTypes or a precise type.
- Docstrings no longer describe both layouts.
- A path of a product file renamed by K48 or K49 that these files name follows its new path (tables of docs/tickets/T1.44/tests-evidences/renames-*.yaml).
Follow AGENT.md 'Harness code'.

Interface (the tests and the code meet on it): .claude/scripts/erp_harness/layout/backend_layout.py:

class BackendLayout:
    BACKEND: ClassVar[str] = "backend"
    LIBRARY_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({"models", "shared"})
    SERVICE_MARKER: ClassVar[str] = "Dockerfile"
    MANIFEST: ClassVar[str] = "pyproject.toml"
    PACKAGE_GLOBS: ClassVar[Tuple[str, ...]] = ("backend/models", "backend/shared/*", "plugins/*", "sdk")
    SERVICE_AREA: ClassVar[str] = r"backend/(?!(?:models|shared)(?![\w-]))[\w-]+(?!\.\w)"
    def __init__(self, root: Path, logger: Optional[Logger] = None) -> None
    def is_service_folder(self, folder: str) -> bool        # True only for backend/&lt;name>, &lt;name> visible, no dot, not a library folder
    def service_of(self, path: str) -> Optional[str]         # backend/&lt;name> or None
    def service_folders(self) -> List[str]                   # backend/&lt;name> holding a Dockerfile, sorted
    def package_folders(self) -> List[str]
    def package_of(self, path: str) -> Optional[str]
    def distributions(self) -> Dict[str, str]
- The SERVICES ClassVar (the D438 folder of `backend/services/<service>`, now `backend/<service>`) is removed.
- Removed modules: erp_harness/layout/commands/move_services_command.py, erp_harness/layout/commands/move_modules_command.py, the packages erp_harness/layout/moves/ and erp_harness/layout/shapes/, erp_harness/layout/models/service_move_report.py, erp_harness/layout/models/module_move.py, the exceptions se_service_move_error.py and se_module_move_*.py of erp_harness/layout/models/exceptions/, and the command files .claude/scripts/layout/move_services.py, move_modules.py and shape_codemod.py.
- Unchanged: erp_harness/layout/derived_files.py, model_importer_areas.py, ci_selection.py and paths/ keep their public classes and signatures.

### <a id="k21"></a>K21: AnnotationScanner: no Any and no object in a type annotation

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K01](#k01), [K19](#k19) | [K23](#k23), [K24](#k24), [K25](#k25), [K26](#k26), [K27](#k27), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33), [K34](#k34), [K35](#k35), [K37](#k37), [K38](#k38), [K54](#k54), [K65](#k65), [K66](#k66), [K67](#k67), [K39](#k39), [K41](#k41), [K42](#k42) |

**Files** (only this task may change them in its wave):

- `tests/conventions/typing/annotation_scanner.py`

**Done when:** `uv run pytest tests/conventions/typing/test_annotation_scanner.py -n 2` passes and `uv run ruff check tests/conventions/typing` passes.

**Brief:**

Write tests/conventions/typing/annotation_scanner.py to the interface of this task, so that tests/conventions/typing/test_annotation_scanner.py passes (acceptance criterion 11 of docs/tickets/T1.44/TICKET.md; D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md, 'Choice' and 'Consequences'). It reads FORCED_ANNOTATIONS from tests/conventions/helpers.py, which K19 adds. Take the shape of tests/conventions/typing/union_scanner.py and AGENT.md: one class, ClassVars, the banners, Google docstrings with only sections after the summary line, and no Any or object annotation of its own. Parse string annotations with ast.parse(mode="eval"). With this file, tests/conventions/typing/ holds five Python files: add no other. test_annotations.py fails on the repository until the sweep tasks have replaced every use, which is expected.

Interface (the tests and the code meet on it): Module tests/conventions/typing/annotation_scanner.py (no base class):

class AnnotationScanner:
    BANNED: ClassVar[FrozenSet[str]] = frozenset({"Any", "object"})
    def __init__(self, root: Path, forced: Optional[FrozenSet[str]] = None) -> None   # forced defaults to tests.conventions.helpers.FORCED_ANNOTATIONS
    def any_or_object_annotations(self) -> List[str]

- Reports every annotation that names Any or object: bare, dotted (typing.Any, builtins.object), inside a subscript (Dict[str, object]) or inside a string annotation (parsed), on a parameter, a return, or an annotated assignment (module, class, ClassVar, instance attribute, local variable).
- Reads every .py file of the src and tests folders of every package (tests.conventions.helpers.package_folders(root)), of the repository's tests/ (root / "tests"), and every harness file (tests.conventions.harness.harness_files.HarnessFiles(root).all_files()); folders of tests.conventions.helpers.SKIPPED_FOLDERS left out.
- A function whose name is in `forced` may name Any or object in its parameters and return.
- Base classes (`class X(object)`) and values (`object()`, `isinstance(v, object)`) are never reported.
- Returns one text per offender, "&lt;path relative to root>:&lt;line> &lt;annotation text>", sorted; [] when clean. Nothing is raised.

tests.conventions.helpers.FORCED_ANNOTATIONS: FrozenSet[str], the names of the functions whose signature Python or a third-party base class forces to name Any or object (for example "__eq__"), one per line with a comment naming who forces it.

Module tests/conventions/typing/test_annotations.py: class TestAnnotations asserting AnnotationScanner(ROOT).any_or_object_annotations() == [].

### <a id="k47"></a>K47: LayerNameScanner: no product file named after its layer or kind

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K46](#k46), [K19](#k19) | [K20](#k20), [K23](#k23), [K42](#k42) |

**Files** (only this task may change them in its wave):

- `tests/conventions/file_names/layer_name_scanner.py`

**Done when:** `uv run pytest tests/conventions/file_names -n 2` passes and `uv run ruff check tests/conventions/file_names` passes.

**Brief:**

Write tests/conventions/file_names/layer_name_scanner.py to the interface of this task, so that tests/conventions/file_names/test_layer_name_scanner.py passes (acceptance criteria 21 and 22 of docs/tickets/T1.44/TICKET.md; D579, docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md, 'Consequences'). Read ENTITY_NAMED_FILES and package_folders from tests/conventions/helpers.py, which K19 brings to that shape. Take the shape of tests/conventions/entities/entity_layer_scanner.py: one class, ClassVar constants, the banners, Google docstrings with only sections after the summary line, no Any or object annotation, no | union. Compare paths in POSIX form relative to the root. test_layer_names.py must pass on the repository once the renames of K48 and K49 have landed. If it fails, list the offending files in your result for K48 (backend/devops) or K49 (the open product) rather than renaming anything.

Interface (the tests and the code meet on it): Module tests/conventions/file_names/layer_name_scanner.py (no base class):

class LayerNameScanner:
    SUFFIXES: ClassVar[Tuple[str, ...]] = ("_service", "_repository", "_store", "_response", "_request")
    def __init__(self, root: Path, listed: Optional[Dict[str, str]] = None) -> None   # listed defaults to tests.conventions.helpers.ENTITY_NAMED_FILES
    def layer_named_files(self) -> List[str]
    def listed_paths_missing(self) -> List[str]

- Reads every .py file under the src/ and tests/ folders of every package of tests.conventions.helpers.package_folders(root) (backend/models, backend/shared/&lt;lib>, backend/&lt;service>, plugins/&lt;plugin>, sdk); folders of tests.conventions.helpers.SKIPPED_FOLDERS left out. The repository's tests/, qa/, .claude/ and .github/ are never read.
- layer_named_files: each such file whose name without ".py" ends in one of SUFFIXES and whose path relative to root (POSIX) is not a key of `listed`; one text per file, "&lt;path relative to root> ends in &lt;suffix>", sorted.
- listed_paths_missing: each key of `listed` that names no file under root; one text per key, "&lt;path> (&lt;entity>) names no file", sorted.
- Both return [] when clean. Nothing is raised.

tests.conventions.helpers.ENTITY_NAMED_FILES: Dict[str, str], path relative to the root to the entity's class name, exactly: {"backend/devops/src/erp_devops/models/requests/bug_or_feature_request.py": "BugOrFeatureRequest", "backend/devops/tests/models/requests/test_bug_or_feature_request.py": "BugOrFeatureRequest", "backend/models/src/erp_models/testing/stand_in/stand_in_request.py": "StandInRequest", "backend/models/tests/testing/stand_in/test_stand_in_request.py": "StandInRequest"}.

Module tests/conventions/file_names/test_layer_names.py: class TestLayerNames, parametrised over the two method names, asserting LayerNameScanner(ROOT).&lt;rule>() == [] (ROOT from tests.conventions.helpers).

### <a id="k56"></a>K56: The D580 scanners and the folders about no entity

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K55](#k55), [K19](#k19) | [K60](#k60), [K61](#k61), [K62](#k62), [K73](#k73), [K57](#k57), [K58](#k58) |

**Files** (only this task may change them in its wave):

- `tests/conventions/entity_folders/entity_folder_scanner.py`
- `tests/conventions/front_ends/front_end_folder_scanner.py`
- `tests/conventions/helpers.py`

**Done when:** `uv run pytest tests/conventions/entity_folders/test_entity_folder_scanner.py tests/conventions/front_ends/test_front_end_folder_scanner.py -n 2` passes; `uv run ruff check tests/conventions` passes.

**Brief:**

Write EntityFolderScanner and FrontEndFolderScanner to the interface of K55 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md), like the other scanners of tests/conventions/, and add NO_ENTITY_FOLDERS to tests/conventions/helpers.py: the folders about no entity that D580 names (the base classes of erp_models/base/, the error families of exceptions/errors/, lifecycle/runnables/, api/exception_handlers/, the test support of erp_testing), each with its reason, and nothing D580 does not name; a kind folder of erp_models is listed only when the owner says so (D580, Assumptions). Do not move files: K57 to K61 do. Leave the other lists of helpers.py as they are. (plan change approved by the person, 2026-12-02)

### <a id="k20"></a>K20: Design pages: the service and repository layers, the repository layout, the back end and the data model

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K19](#k19), [K15](#k15), [K16](#k16), [K17](#k17), [K47](#k47), [K48](#k48), [K49](#k49) | [K63](#k63) |

**Files** (only this task may change them in its wave):

- `docs/technical/architecture/service-and-repository-layers.md`
- `docs/technical/architecture/repository-layout.md`
- `docs/technical/architecture/backend.md`
- `docs/technical/data/data-model.md`

**Done when:** `uv run pytest tests/layout/test_repository_paths.py -n 2` passes on these pages; `grep -nE '_not_supported|LAYOUT_PENDING|[a-z]_(service|repository|store)\.py' docs/technical/architecture/service-and-repository-layers.md docs/technical/architecture/repository-layout.md docs/technical/architecture/backend.md docs/technical/data/data-model.md` prints only lines that say these are gone.

**Brief:**

Bring the design pages up to date (acceptance criteria 20 and 24 of docs/tickets/T1.44/TICKET.md).
(1) docs/technical/architecture/service-and-repository-layers.md, with D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md): the bases with no __init__. `_unsupported(operation)` logs at ERROR and returns SEOperationNotSupportedError, which the operation raises as `raise self._unsupported("<operation>")`, in place of the raising `_not_supported`. Each edition has its own 405 handler: erp_context's for the open product, and devops's own copy (D388, docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md). The constructor takes the logger last. Repositories are injected and named after their entity. Notes: lists the commands and the unsupported operations. Each class has a parametrised test_unsupported_operations.py. Name the tests that enforce each trait (tests/conventions/entities/operations/ and tests/conventions/entities/wiring/, with their method names). The skips are ended: no LAYOUT_PENDING or ENTITY_LAYERS_PENDING, and every package is judged.
(2) In docs/technical/architecture/repository-layout.md, state that the transition is over. One layout is read by the harness, CI and the start rule, and the layout codemods are removed. tests/conventions/ enforces the endpoint, docstring, typing (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md) and file-name rules.
(3) In the four pages, every product file named after its layer follows D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md): service/&lt;entity>/&lt;entity>.py, storage/&lt;entity>/&lt;entity>.py, erp_entities/service/base.py and the other renames of docs/tickets/T1.44/tests-evidences/renames-devops.yaml and renames-open.yaml. Say that a file is named after its entity or action and that its class keeps its suffix, and name the exceptions listed in ENTITY_NAMED_FILES of tests/conventions/helpers.py.
Name the old services folder only as `backend/services/<service>` (now `backend/<service>`) on one line. Plain British English, no em dash.

### <a id="k22"></a>K22: The done tickets' document rewriter, and RepositoryPaths on docs/tickets/

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K11](#k11), [K17](#k17) | [K39](#k39), [K42](#k42), [K72](#k72), [K36](#k36) |

**Files** (only this task may change them in its wave):

- `.claude/scripts/erp_harness/layout/paths/ticket_documents_rewriter.py`
- `.claude/scripts/erp_harness/layout/paths/repository_paths.py`
- `.claude/scripts/erp_harness/layout/commands/rewrite_ticket_documents_command.py`
- `.claude/scripts/layout/rewrite_ticket_documents.py`

**Done when:** `uv run pytest tests/harness/layout/paths tests/harness/layout/commands -n 2` passes; `uv run pytest tests/layout/test_repository_paths.py -n 2` passes but for test_the_repository_names_no_dead_path on the documents of the done tickets, which K36 rewrites.

**Brief:**

Build the script that rewrites the documents of the done tickets, to the interface of this task, and extend RepositoryPaths to docs/tickets/ for retired paths (acceptance criteria 3, 4 and 23 of docs/tickets/T1.44/TICKET.md). The sources are D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consequences': T1.44 rewrites the documents of the done tickets, so that their check scripts still print nothing) and D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md: the renamed paths are moved paths). K17 leaves layout/commands/__init__.py as an empty package file: keep it so, and list the command in it only if the other command packages list theirs. Every TICKET.md, PLAN.md and other document of an open ticket, T1.44's own included, must keep passing. A line that states the move (`backend/services/<service>` and `backend/<service>` on one line) is no problem. Bring repository_paths.py to D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): its `Dict[str, object]` becomes erp_harness.models.json_types.JsonTypes.Object. Bring it to the D576 docstring rule too. Follow AGENT.md 'Harness code': a thin command file, HarnessCommand, no module docstring, logs on stderr.

Interface (the tests and the code meet on it): Module .claude/scripts/erp_harness/layout/paths/ticket_documents_rewriter.py:

class TicketDocumentsRewriter:
    TICKETS: ClassVar[str] = "docs/tickets"
    SUFFIXES: ClassVar[Tuple[str, ...]] = (".md", ".json", ".yaml")
    def __init__(self, root: Path, moves: Dict[str, str], logger: Optional[Logger] = None) -> None
    def rewrite_text(self, text: str) -> str
    def rewrite_ticket(self, ticket: str) -> List[str]
- rewrite_text: each line through RetiredLines().rewrite_line (erp_harness.layout.paths.retired_lines; `backend/services/<service>` becomes `backend/<service>`), then each key of `moves` (an old file path or dotted module) replaced by its value, longest key first, only where the key is not followed by a letter, a digit, "_" or "-"; idempotent.
- rewrite_ticket("T1.20"): rewrites in place every file with a suffix of SUFFIXES under &lt;root>/docs/tickets/T1.20/, returns the relative paths of the changed files, sorted. A missing ticket folder returns [].

Module .claude/scripts/erp_harness/layout/commands/rewrite_ticket_documents_command.py:

class RewriteTicketDocumentsCommand(HarnessCommand):   # erp_harness.commands.harness_command
    def handle(self, argv: List[str]) -> int
- Usage: rewrite_ticket_documents.py --moves &lt;yaml> --ticket &lt;ID> [--ticket &lt;ID> ...] [--root &lt;root>] [--check]. The moves file is YAML with one mapping `moves:` of old path or dotted module to new one.
- Prints each rewritten file and returns 0; with --check rewrites nothing, prints each file that would change, returns 1 when any would, else 0; an unreadable or malformed moves file prints a message to stderr and returns 2; a usage error returns 2 (argparse).

Command file .claude/scripts/layout/rewrite_ticket_documents.py: the block of AGENT.md 'Harness code', running RewriteTicketDocumentsCommand().main(sys.argv[1:]).

.claude/scripts/erp_harness/layout/paths/repository_paths.py: RepositoryPaths keeps its constructor and public methods (scanned_files, link_problems, build_path_problems, retired_path_problems, problems); retired_path_problems() now reads docs/tickets/ too; link_problems() still leaves docs/tickets/ out.

### <a id="k23"></a>K23: AGENT.md and CLAUDE.md: docstrings, harness code, typing, the layers, file names, the layout pointer

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K19](#k19), [K14](#k14), [K13](#k13), [K21](#k21), [K15](#k15), [K16](#k16), [K47](#k47), [K51](#k51), [K53](#k53) | [K62](#k62), [K82](#k82) |

**Files** (only this task may change them in its wave):

- `AGENT.md`
- `CLAUDE.md`

**Done when:** `uv run pytest tests/layout/test_repository_paths.py -n 2` passes on AGENT.md and CLAUDE.md; `grep -n 'LAYOUT_PENDING\|truly opaque\|customer_service' AGENT.md` prints nothing; `grep -n 'named after the entity or action it is about' AGENT.md` prints the File shape line; the Typing, Docstrings and comments, Harness code, File shape and Rules a test enforces sections state the rules above.

**Brief:**

Update AGENT.md and CLAUDE.md to the rules this ticket enforces (acceptance criteria 7, 10, 11, 20 and 24 of docs/tickets/T1.44/TICKET.md). AGENT.md:
- 'Docstrings and comments': the summary line is followed only by Google sections (Attributes:, Args:, Returns:, Yields:, Raises:, Notes:), and every other detail sits under Notes:. An endpoint's docstring is its OpenAPI description, a line \f, then its sections, and no other docstring holds \f. Every endpoint is an async def (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md).
- 'Harness code': the same docstring rule, with what a file does under its class's Notes:.
- 'Typing' (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): drop the sentence that allows object. No Any and no object in any annotation of any Python file, the harness's included. Use JsonValue, precise models, generics, a Protocol or a Union, and in the harness JsonTypes.Value and JsonTypes.Object of erp_harness.models.json_types and erp_ci.models.json_types. The forced signatures are listed by name in FORCED_ANNOTATIONS of tests/conventions/helpers.py.
- The service and repository layers (D578, docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md): the five async operations; get in a service, read in a repository; `_unsupported`, which returns the error, and the `raise self._unsupported("<operation>")` body; the logger last; repositories injected and named after their entity; Notes: listing the commands and the unsupported operations; a parametrised test_unsupported_operations.py; each edition's own 405 handler.
- 'File shape' (D579, docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md): replace "Each class has its own file, named after the class: `CustomerService` in `customer_service.py`." with "Each class has its own file, named after the entity or action it is about, never after its layer or kind: `CustomerService` in `service/customers/customer.py`." Make every example follow: `from service.customers.customer import CustomerService`, `tests/service/customers/customer/`, `from tests.service.customers.customer.helpers import a_customer`.
- 'Rules a test enforces': add the twelve new rules. One of them is the bullet "A Python file of `backend/`, `plugins/` or `sdk/` whose name ends in `_service`, `_repository`, `_store`, `_response` or `_request`, but for the files listed in `tests/conventions/helpers.py`, named after an entity whose own name ends in that word. See [File shape](#file-shape)." Remove every mention of LAYOUT_PENDING and of a transition list.
CLAUDE.md: a pointer to the layout (D576, and AGENT.md 'Layout' and 'Mono-repo'), now that the transition is over.
Name the old services folder only as `backend/services/<service>` (now `backend/<service>`) on one line. Plain British English, no em dash. Also add to AGENT.md 'Rules a test enforces' the bullet: "A class outside `src/models/` that logs and does not take `logger: Optional[Logger] = None` as its last constructor argument, set with `self.logger = logger if logger else getLogger(__name__)` or passed last to `super().__init__`. See [Logging](#logging)." (tests/conventions/loggers/, plan change asked by the person on 2026-12-01). Also (criterion 28): in AGENT.md's File shape, state that every method under the "Internal Helpers Methods" banner starts with an underscore, and add to Rules a test enforces the bullet "A method under a class's Internal Helpers Methods banner whose name does not start with an underscore" (tests/conventions/banners/).

### <a id="k24"></a>K24: Remove the old layout from CI's change detection and Bruno collections

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K02](#k02), [K18](#k18), [K13](#k13), [K21](#k21) | [K42](#k42), [K70](#k70), [K71](#k71) |

**Files** (only this task may change them in its wave):

- `.github/scripts/erp_ci/changes/`
- `.github/scripts/erp_ci/api/`

**Done when:** `uv run pytest tests/ci/detect_changes tests/ci/bruno_collection tests/ci/export_openapi -n 2` passes; `uv run pytest tests/conventions/docstrings/test_docstring_sections.py tests/conventions/typing/test_annotations.py -n 2` lists no offender under .github/scripts/erp_ci/changes/ or .github/scripts/erp_ci/api/.

**Brief:**

The CI reads the D576 layout only (acceptance criterion 2 of docs/tickets/T1.44/TICKET.md; D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consequences'; TKT-27). Make the tests of K02 pass to the interface of this task. Drop the SERVICES ClassVar and every branch that reads the old services folder of `backend/services/<service>` (now `backend/<service>`). In the same folders, bring every docstring to the D576 rule (only Google sections after the summary line, details under Notes:) and every annotation to D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object, using erp_ci.models.json_types.JsonTypes. A forced signature missing from FORCED_ANNOTATIONS goes in your result for K19's owner. A path of a product file renamed by D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; tables of K48 and K49) follows its new path. Follow AGENT.md 'Harness code'.

Interface (the tests and the code meet on it): .github/scripts/erp_ci/changes/change_discovery.py: its class keeps every public method and signature; it reads only the D576 layout: a service is a folder backend/&lt;name>/ holding a Dockerfile (or the manifest the method reads), models and shared and hidden or _ folders left out; the SERVICES ClassVar (the D438 folder of `backend/services/<service>`, now `backend/<service>`) is removed.
.github/scripts/erp_ci/changes/models/change_selection.py, .github/scripts/erp_ci/changes/commands/detect_changes_command.py: same fields and usage, services named backend/&lt;name> only.
.github/scripts/erp_ci/api/bruno_renderer.py and .github/scripts/erp_ci/api/commands/bruno_collection_command.py: --service backend/&lt;name> only; usage text names backend/&lt;name>.

### <a id="k25"></a>K25: CI docstrings and typing: agents, commands, contracts, feature_study, github, pulls, releases, repository

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K18](#k18), [K13](#k13), [K21](#k21), [K14](#k14) | [K70](#k70), [K71](#k71) |

**Files** (only this task may change them in its wave):

- `.github/scripts/erp_ci/__init__.py`
- `.github/scripts/erp_ci/agents/`
- `.github/scripts/erp_ci/commands/`
- `.github/scripts/erp_ci/contracts/`
- `.github/scripts/erp_ci/feature_study/`
- `.github/scripts/erp_ci/github/`
- `.github/scripts/erp_ci/pulls/`
- `.github/scripts/erp_ci/releases/`
- `.github/scripts/erp_ci/repository/`

**Done when:** `uv run pytest tests/conventions/docstrings/test_docstring_sections.py tests/conventions/typing/test_annotations.py -n 2` lists no offender under the listed folders; `uv run pytest tests/ci/agent_run_report tests/ci/agents_token tests/ci/approval_guard tests/ci/release tests/ci/rulesets tests/ci/feature_study -n 2` passes, one folder at a time; `uv run ruff check .github/scripts` passes.

**Brief:**

Bring the listed folders of erp_ci to the rules this ticket adds (acceptance criteria 9, 10 and 11 of docs/tickets/T1.44/TICKET.md). The D576 docstring rule (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'): only Google sections after the summary line, every other detail under Notes:, no \f. D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object in an annotation, replaced by erp_ci.models.json_types.JsonTypes.Value or JsonTypes.Object, a precise dataclass, a generic or a Protocol. A signature that Python or a third-party base forces, and that is missing from FORCED_ANNOTATIONS of tests/conventions/helpers.py, goes in your result for K19's owner. Never work around it. A path of a product file renamed by D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; tables of K48 and K49) that these files name follows its new path. Change no behaviour, no printed output and no public name. Follow AGENT.md 'Harness code'. Interface: No new module. K25 edits existing modules of .github/scripts/erp_ci/ (agents, commands, contracts, feature_study, github, pulls, releases, repository) for docstrings and D577 typing, with no change to any public name or signature beyond its annotations. .github/scripts/erp_ci/__init__.py already exists (empty, tracked) and stays empty. It uses erp_ci.models.json_types.JsonTypes (Value, Object), created by K18.

### <a id="k26"></a>K26: CI docstrings and typing: runs, spec_checks, specs, triage

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K18](#k18), [K13](#k13), [K21](#k21), [K14](#k14) | [K70](#k70), [K71](#k71) |

**Files** (only this task may change them in its wave):

- `.github/scripts/erp_ci/runs/`
- `.github/scripts/erp_ci/spec_checks/`
- `.github/scripts/erp_ci/specs/`
- `.github/scripts/erp_ci/triage/`

**Done when:** `uv run pytest tests/conventions/docstrings/test_docstring_sections.py tests/conventions/typing/test_annotations.py -n 2` lists no offender under the listed folders; `uv run pytest tests/ci/resume_run tests/ci/spec_checks tests/ci/specs_feature tests/ci/spec_pull_request tests/ci/triage -n 2` passes, one folder at a time; `uv run ruff check .github/scripts` passes.

**Brief:**

Bring the listed folders of erp_ci to the rules this ticket adds (acceptance criteria 9, 10 and 11 of docs/tickets/T1.44/TICKET.md). The D576 docstring rule (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'): only Google sections after the summary line, every other detail under Notes:, no \f. D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object in an annotation, replaced by erp_ci.models.json_types.JsonTypes.Value or JsonTypes.Object, a precise dataclass, a generic or a Protocol. A forced signature missing from FORCED_ANNOTATIONS of tests/conventions/helpers.py goes in your result for K19's owner. A path of a product file renamed by D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; tables of K48 and K49) follows its new path. Change no behaviour, no printed output and no public name. Follow AGENT.md 'Harness code'.

### <a id="k27"></a>K27: devops api: endpoints, docstrings and typing

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K19](#k19), [K14](#k14), [K13](#k13), [K21](#k21), [K15](#k15), [K16](#k16), [K48](#k48), [K51](#k51), [K53](#k53), [K69](#k69) | [K40](#k40), [K57](#k57), [K44](#k44) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/`
- `backend/devops/src/erp_devops/__init__.py`
- `backend/devops/tests/api/v1/copies/conftest.py`
- `backend/devops/tests/api/test_app_lifespan.py`
- `backend/devops/tests/api/openapi_before.json`

**Done when:** `uv run pytest tests/conventions -n 2` lists no offender under backend/devops/src/erp_devops/api/, but a missing unsupported-operations test; `uv run --package devops pytest backend/devops/tests -n 2` passes; `uv run mypy backend/devops/src` and `uv run ruff check backend/devops` pass. `grep -rn 'RunProblemBuilder\|run_problem_builder' backend/devops` prints nothing, and `grep -rln 'application/problem+json' backend/devops/src` lists only api/exception_handlers/.

**Brief:**

K27 is split in four by layer (plan change approved by the person, 2026-12-02): this task keeps erp_devops/api/ and the package root; K65 takes service/, K66 storage/, entities/ and lifecycle/, K67 models/. A finding in another layer goes in your result for its owner. Leave the closed devops service passing every new rule of tests/conventions/ (acceptance criteria 8 to 19 of docs/tickets/T1.44/TICKET.md), on the files K48 renamed.
- D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'): every endpoint of api/ is an async def, and its docstring is the OpenAPI description, a line \f, then Google sections. No \f elsewhere. In every docstring, only Google sections follow the summary line.
- D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object annotation. For example, the body of UserTicketRepository._post(self, path: str, body: Dict[str, object]) becomes pydantic's JsonValue or a precise model. devops imports no erp_models (D388, docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md, the AGPL boundary).
- D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md): five async operations; get in a service and read in a repository; `_unsupported` returning the error, and `raise self._unsupported("<operation>")` bodies; the logger last; repositories injected and named after their entity; Notes: listing the commands and the unsupported operations. Its bases of erp_devops/entities/ have no __init__.
T1.40 built most of it, so change only what the scanners report, and keep the behaviour and the OpenAPI document (tests/api/test_openapi.py). K40 writes the missing test_unsupported_operations.py files: list them in your result for it. Do not rename any file.

Interface (the tests and the code meet on it): No new module. The services of erp_devops/service/&lt;entity>/&lt;entity>.py and the repositories of erp_devops/storage/&lt;entity>/&lt;entity>.py (D579 names, after K48) keep their public class names and take the D578 shape: BaseService[ResourceT, KeyT, CreateT, ChangeT, QueryT] of erp_devops/entities/services/base.py and BaseRepository[RecordT, KeyT, CreateT, ChangeT, QueryT] of erp_devops/entities/repositories/base.py (no __init__, `_unsupported(self, operation: str) -> SEOperationNotSupportedError`), async create/get/update/delete/list (service) and create/read/update/delete/list (repository), `__init__(..., logger: Optional[Logger] = None)`, each repository an `Optional[<X>Repository] = None` parameter. Endpoints: `async def` with docstring description, `\f`, Google sections. Also make every class of the files you own follow AGENT.md 'Logging' as tests/conventions/loggers/test_logger_arguments.py checks it (plan change asked by the person on 2026-12-01): a class outside models that logs takes `logger: Optional[Logger] = None` as its LAST constructor argument and sets `self.logger = logger if logger else getLogger(__name__)` (import Logger and getLogger from logging), or passes logger last to super().__init__; known today: erp_logging's ContextFilter (written with logging.Logger and logging.getLogger), and any breach T1.12 or T1.43 leave behind. `uv run pytest tests/conventions/loggers -n 2` must pass for your files. Also (plan change approved by the person on 2026-12-01, criterion 27, no redundancy): T1.12 left the runs router building its own application/problem+json answers through `RunProblemBuilder` (api/v1/runs/run_problem_builder.py, renamed by K48), beside devops' `ProblemHandler` family (api/exception_handlers/), which answers from the error catalogue. Fold it in: the runs router raises its errors and lets the registered `ProblemHandler` answer them, each with a code added to devops' error catalogue (conf/catalogs/), keeping the fields at fault in the answer as the handler's body allows; delete `RunProblemBuilder` and its module, and leave no other hand-built problem+json body under backend/devops/src. Also (criterion 28, plan change approved by the person on 2026-12-01): rename every method under an "Internal Helpers Methods" banner of backend/devops/src/erp_devops (e.g. Masker.collect, collect_texts, mask_text, mask_node, mask_with in service/masking/masker.py, YamlCatalog.read_mapping) so that it starts with an underscore, and every caller with it (move a Pydantic validator above the banners instead of renaming it); `uv run pytest tests/conventions/banners -n 2` lists no breach under your files. Every docstring also lists each parameter but self and cls under Args:, has Returns: (or Yields:) when the function returns a value, and Raises: when its own body raises (AGENT.md 'Docstrings and comments', enforced by DocstringCompletenessScanner of K69: `uv run pytest tests/conventions/docstrings/completeness -n 2`). Also (plan change approved by the person on 2026-12-02, after wave 4): you own the three api tests your changes break, and fix them: the `client` fixture of backend/devops/tests/api/v1/copies/conftest.py registers devops' problem handler before include_router, as the application factory does, so the copies routes answer 404, 409 and 422 again; backend/devops/tests/api/test_app_lifespan.py passes the logger by keyword, now that it is the last argument; and backend/devops/tests/api/openapi_before.json takes the three descriptions that changed (POST /v1/copies, GET /v1/copies/{run_id}, GET /v1/copies/{run_id}/mcp-config), regenerated from app.openapi() with json.dumps(..., sort_keys=True, indent=2), every other part unchanged.

### <a id="k28"></a>K28: Harness docstrings and typing: commands, contracts, markdown, plans, specs, docs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K18](#k18), [K13](#k13), [K21](#k21), [K14](#k14) | [K72](#k72) |

**Files** (only this task may change them in its wave):

- `.claude/scripts/erp_harness/__init__.py`
- `.claude/scripts/erp_harness/commands/`
- `.claude/scripts/erp_harness/contracts/`
- `.claude/scripts/erp_harness/markdown/`
- `.claude/scripts/erp_harness/plans/`
- `.claude/scripts/erp_harness/specs/`
- `.claude/scripts/erp_harness/docs/`

**Done when:** `uv run pytest tests/conventions/docstrings/test_docstring_sections.py tests/conventions/typing/test_annotations.py tests/conventions/endpoints/test_endpoints.py -n 2` lists no offender under the listed folders; `uv run pytest tests/harness/plan tests/harness/check_plan tests/harness/work_contract tests/conventions/harness -n 2` passes, one folder at a time; `uv run ruff check .claude/scripts` passes.

**Brief:**

Rewrite the harness docstrings and typing of the listed folders of erp_harness (acceptance criteria 10 and 11 of docs/tickets/T1.44/TICKET.md). The D576 docstring rule (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'): only Google sections after the summary line, every other detail under Notes:, no \f. D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object in an annotation, replaced by erp_harness.models.json_types.JsonTypes.Value or JsonTypes.Object, a precise dataclass, a generic or a Protocol. A forced signature missing from FORCED_ANNOTATIONS of tests/conventions/helpers.py goes in your result for K19's owner. A path of a product file renamed by D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; tables of K48 and K49) that these files name follows its new path. Change no behaviour, no printed output and no public name. Follow AGENT.md 'Harness code' (TKT-33). Interface: No new module. K28 edits existing modules of .claude/scripts/erp_harness/ (commands, contracts, markdown, plans, specs, docs) for docstrings and D577 typing, with no change to any public name or signature beyond its annotations. .claude/scripts/erp_harness/__init__.py already exists (empty, tracked) and stays empty. It uses erp_harness.models.json_types.JsonTypes (Value, Object), created by K18.

### <a id="k29"></a>K29: Harness docstrings and typing: github, hooks

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K18](#k18), [K13](#k13), [K21](#k21), [K14](#k14) | [K72](#k72) |

**Files** (only this task may change them in its wave):

- `.claude/scripts/erp_harness/github/`
- `.claude/scripts/erp_harness/hooks/`

**Done when:** `uv run pytest tests/conventions/docstrings/test_docstring_sections.py tests/conventions/typing/test_annotations.py -n 2` lists no offender under the two folders; `uv run pytest tests/harness/board tests/harness/gitflow tests/harness/guard_role tests/harness/guard_ownership tests/harness/check_touched tests/harness/format_edited -n 2` passes, one folder at a time; `uv run ruff check .claude/scripts` passes.

**Brief:**

Rewrite the harness docstrings and typing of erp_harness/github/ and erp_harness/hooks/ (acceptance criteria 10 and 11 of docs/tickets/T1.44/TICKET.md). The D576 docstring rule (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'): only Google sections after the summary line, every other detail under Notes:, no \f. D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object in an annotation; use erp_harness.models.json_types.JsonTypes or precise types. A forced signature missing from FORCED_ANNOTATIONS of tests/conventions/helpers.py goes in your result for K19's owner. A renamed product path (D579, docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; tables of K48 and K49) follows its new path. Change no behaviour, no hook message and no public name. Follow AGENT.md 'Harness code' (TKT-33).

### <a id="k30"></a>K30: Harness docstrings and typing: repair, team

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K18](#k18), [K13](#k13), [K21](#k21), [K14](#k14) | [K72](#k72) |

**Files** (only this task may change them in its wave):

- `.claude/scripts/erp_harness/repair/`
- `.claude/scripts/erp_harness/team/`

**Done when:** `uv run pytest tests/conventions/docstrings/test_docstring_sections.py tests/conventions/typing/test_annotations.py -n 2` lists no offender under the two folders; `uv run pytest tests/harness/repair tests/harness/worker_handoff tests/harness/worker_handoff_evidence tests/harness/worker_record -n 2` passes, one folder at a time; `uv run ruff check .claude/scripts` passes.

**Brief:**

Rewrite the harness docstrings and typing of erp_harness/repair/ and erp_harness/team/ (acceptance criteria 10 and 11 of docs/tickets/T1.44/TICKET.md). The D576 docstring rule (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'): only Google sections after the summary line, every other detail under Notes:, no \f. D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object in an annotation; use erp_harness.models.json_types.JsonTypes or precise types. A forced signature missing from FORCED_ANNOTATIONS goes in your result for K19's owner. A renamed product path (D579, docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; tables of K48 and K49) follows its new path. Change no behaviour and no public name. Follow AGENT.md 'Harness code' (TKT-33).

### <a id="k31"></a>K31: Harness docstrings and typing: reports

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K18](#k18), [K13](#k13), [K21](#k21), [K14](#k14) | [K72](#k72) |

**Files** (only this task may change them in its wave):

- `.claude/scripts/erp_harness/reports/`

**Done when:** `uv run pytest tests/conventions/docstrings/test_docstring_sections.py tests/conventions/typing/test_annotations.py -n 2` lists no offender under .claude/scripts/erp_harness/reports/; `uv run pytest tests/harness/roadmap_gantt tests/harness/progress tests/harness/efficiency -n 2` passes, one folder at a time; `uv run ruff check .claude/scripts` passes.

**Brief:**

Rewrite the harness docstrings and typing of erp_harness/reports/ (acceptance criteria 10 and 11 of docs/tickets/T1.44/TICKET.md). The D576 docstring rule (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'): only Google sections after the summary line, every other detail under Notes:, no \f. D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object in an annotation; use erp_harness.models.json_types.JsonTypes or precise types. A forced signature missing from FORCED_ANNOTATIONS goes in your result for K19's owner. A renamed product path (D579, docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; tables of K48 and K49) follows its new path. Change no behaviour, no report text and no public name. Follow AGENT.md 'Harness code' (TKT-33).

### <a id="k32"></a>K32: Harness docstrings and typing: tickets

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K18](#k18), [K13](#k13), [K21](#k21), [K14](#k14) | [K72](#k72) |

**Files** (only this task may change them in its wave):

- `.claude/scripts/erp_harness/tickets/`

**Done when:** `uv run pytest tests/conventions/docstrings/test_docstring_sections.py tests/conventions/typing/test_annotations.py -n 2` lists no offender under .claude/scripts/erp_harness/tickets/; `uv run pytest tests/harness/tickets tests/harness/check_ticket tests/harness/planner_facts -n 2` passes, one folder at a time; `python3 .claude/scripts/tickets/tickets.py check T1.44` runs; `uv run ruff check .claude/scripts` passes.

**Brief:**

Rewrite the harness docstrings and typing of erp_harness/tickets/ (acceptance criteria 6, 10 and 11 of docs/tickets/T1.44/TICKET.md). The D576 docstring rule (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'): only Google sections after the summary line, every other detail under Notes:, no \f. D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object in an annotation; use erp_harness.models.json_types.JsonTypes or precise types. A forced signature missing from FORCED_ANNOTATIONS goes in your result for K19's owner. Any remaining read of the old services folder of `backend/services/<service>` (now `backend/<service>`) goes, since the start rule reads one layout. A renamed product path (D579, docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; tables of K48 and K49) follows its new path. Change no behaviour beyond that, and no public name. Follow AGENT.md 'Harness code' (TKT-33).

### <a id="k33"></a>K33: Harness docstrings and typing: verification, checks

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K18](#k18), [K13](#k13), [K21](#k21), [K14](#k14) | [K72](#k72), [K78](#k78) |

**Files** (only this task may change them in its wave):

- `.claude/scripts/erp_harness/verification/`
- `.claude/scripts/erp_harness/checks/`

**Done when:** `uv run pytest tests/conventions/docstrings/test_docstring_sections.py tests/conventions/typing/test_annotations.py -n 2` lists no offender under the two folders; `uv run pytest tests/harness/checks tests/harness/verification tests/harness/signals tests/harness/weakening -n 2` passes, one folder at a time; `uv run ruff check .claude/scripts` passes.

**Brief:**

Rewrite the harness docstrings and typing of erp_harness/verification/ and erp_harness/checks/ (acceptance criteria 2, 10 and 11 of docs/tickets/T1.44/TICKET.md). The D576 docstring rule (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'): only Google sections after the summary line, every other detail under Notes:, no \f. D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object in an annotation; use erp_harness.models.json_types.JsonTypes or precise types. A forced signature missing from FORCED_ANNOTATIONS goes in your result for K19's owner. Any remaining read of the old services folder of `backend/services/<service>` (now `backend/<service>`) goes. A renamed product path (D579, docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; tables of K48 and K49) follows its new path. Change no behaviour beyond that, and no public name. Follow AGENT.md 'Harness code' (TKT-33).

### <a id="k34"></a>K34: erp_models source: docstrings and typing

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K19](#k19), [K14](#k14), [K13](#k13), [K21](#k21), [K49](#k49), [K53](#k53) | [K41](#k41), [K58](#k58), [K43](#k43) |

**Files** (only this task may change them in its wave):

- `backend/models/src/erp_models/`

**Done when:** `uv run pytest tests/conventions/docstrings/test_docstring_sections.py tests/conventions/typing/test_annotations.py -n 2` lists no offender under backend/models/src/; `uv run --package erp-models pytest backend/models/tests -n 2` passes; `uv run mypy backend/models/src` passes.

**Brief:**

Bring backend/models/src/erp_models/ to the docstring rule of D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings': only Google sections after the summary line, details under Notes:, no \f) and to D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md: no Any or object annotation, replaced by JsonValue, precise models or generics). This is acceptance criteria 10 and 11 of docs/tickets/T1.44/TICKET.md. A signature Python or pydantic forces, missing from FORCED_ANNOTATIONS of tests/conventions/helpers.py, goes in your result for K19's owner. Models never log (AGENT.md). Change no behaviour and no public name. The file stand_in_request.py keeps its name: it is listed in ENTITY_NAMED_FILES (D579, docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md). backend/models/importers.yaml belongs to no task: do not edit it. Also (criterion 28, plan change approved by the person on 2026-12-01): rename every method under an "Internal Helpers Methods" banner of backend/models/src/erp_models (e.g. RuleVersion's validators, which move above the banners) so that it starts with an underscore, and every caller with it (move a Pydantic validator above the banners instead of renaming it); `uv run pytest tests/conventions/banners -n 2` lists no breach under your files.

### <a id="k35"></a>K35: platform source: endpoints, docstrings, typing and the D578 shape

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K19](#k19), [K14](#k14), [K13](#k13), [K21](#k21), [K15](#k15), [K16](#k16), [K49](#k49) | [K41](#k41), [K59](#k59), [K44](#k44) |

**Files** (only this task may change them in its wave):

- `backend/platform/src/erp_platform/`

**Done when:** `uv run pytest tests/conventions -n 2` lists no offender under backend/platform/src/, but a missing unsupported-operations test; `uv run --package platform pytest backend/platform/tests -n 2` passes; `uv run mypy backend/platform/src` and `uv run ruff check backend/platform` pass.

**Brief:**

Leave the open platform service passing every new rule of tests/conventions/ (acceptance criteria 8 to 19 of docs/tickets/T1.44/TICKET.md), on the files K49 renamed.
- D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'): every endpoint an async def, with a docstring of description, a line \f, then Google sections, and only Google sections after the summary line everywhere else.
- D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object annotation, replaced by JsonValue or precise models of erp_models.
- D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md): each service and repository on erp_entities' BaseService and BaseRepository (erp_entities.service.base, erp_entities.storage.base after K49), with five async operations, get in a service and read in a repository, `raise self._unsupported("<operation>")` bodies, the logger last, repositories injected and named after their entity, and Notes: listing the commands and the unsupported operations. The open edition's 405 handler is erp_context's.
Keep the behaviour, the OpenAPI document and the public names. K41 writes the missing test_unsupported_operations.py files: list them in your result for it. Do not rename any file.

Interface (the tests and the code meet on it): No new module. The services of erp_platform/service/&lt;entity>/&lt;entity>.py (ContractService in service/contracts/contract.py, HealthService in service/health/health.py, ProblemService in service/problems/problem.py) and the repositories of erp_platform/storage/&lt;entity>/&lt;entity>.py (ErrorCodeRepository in storage/catalogs/error_code.py, OpenApiDocumentRepository in storage/contracts/open_api_document.py) keep their public class names and take the D578 shape on erp_entities.service.base.BaseService and erp_entities.storage.base.BaseRepository: async create/get/update/delete/list (service), create/read/update/delete/list (repository), unsupported ones `raise self._unsupported("<operation>")`, `__init__(..., logger: Optional[Logger] = None)`, each repository an `Optional[<X>Repository] = None` parameter. Endpoints: `async def` with docstring description, `\f`, Google sections.

### <a id="k37"></a>K37: Shared libraries source (config, context, country-rules, entities, lifecycle): docstrings, typing, bases

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K19](#k19), [K14](#k14), [K13](#k13), [K21](#k21), [K15](#k15), [K16](#k16), [K49](#k49), [K51](#k51), [K53](#k53), [K69](#k69) | [K41](#k41), [K59](#k59), [K43](#k43), [K77](#k77) |

**Files** (only this task may change them in its wave):

- `backend/shared/config/src/`
- `backend/shared/context/src/`
- `backend/shared/country-rules/src/`
- `backend/shared/entities/src/`
- `backend/shared/lifecycle/src/`

**Done when:** `uv run pytest tests/conventions -n 2` lists no offender under the five src folders; `uv run --package <name> pytest <folder>/tests -n 2` passes for erp-config, erp-context, erp-country-rules, erp-entities and erp-lifecycle; `uv run mypy backend/shared/*/src` passes for them.

**Brief:**

Bring the src folders of erp-config, erp-context, erp-country-rules, erp-entities and erp-lifecycle to the rules of this ticket (acceptance criteria 10 to 14 of docs/tickets/T1.44/TICKET.md).
- The docstring rule of D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'): only Google sections after the summary line, details under Notes:, no \f.
- D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object annotation. A forced signature missing from FORCED_ANNOTATIONS of tests/conventions/helpers.py goes in your result for K19's owner.
- The bases of erp_entities keep the D578 shape (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md): no __init__, five @abstractmethod async operations, and `_unsupported(operation)`, which logs at ERROR and returns SEOperationNotSupportedError. T1.43 aligned them, so change only what the scanners report.
- erp_context's 405 handler is the open edition's own (D578, 'each edition's own 405 handler').
K49 renamed the files (D579, docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md): work on the new names and rename nothing. Change no behaviour and no public name.

Interface (the tests and the code meet on it): No new module. erp_entities keeps BaseService[ResourceT, KeyT: Hashable, CreateT, ChangeT, QueryT] (module erp_entities.service.base, after K49) and BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT] (module erp_entities.storage.base): ABC, no __init__, `_unsupported(self, operation: str) -> SEOperationNotSupportedError`, five @abstractmethod async operations. Every other public class and signature keeps its name; only annotations and docstrings change. Also make every class of the files you own follow AGENT.md 'Logging' as tests/conventions/loggers/test_logger_arguments.py checks it (plan change asked by the person on 2026-12-01): a class outside models that logs takes `logger: Optional[Logger] = None` as its LAST constructor argument and sets `self.logger = logger if logger else getLogger(__name__)` (import Logger and getLogger from logging), or passes logger last to super().__init__; known today: erp_logging's ContextFilter (written with logging.Logger and logging.getLogger), and any breach T1.12 or T1.43 leave behind. `uv run pytest tests/conventions/loggers -n 2` must pass for your files. Also (criterion 28, plan change approved by the person on 2026-12-01): rename every method under an "Internal Helpers Methods" banner of the config, context, country-rules and entities libraries so that it starts with an underscore, and every caller with it (move a Pydantic validator above the banners instead of renaming it); `uv run pytest tests/conventions/banners -n 2` lists no breach under your files. Every docstring also lists each parameter but self and cls under Args:, has Returns: (or Yields:) when the function returns a value, and Raises: when its own body raises (AGENT.md 'Docstrings and comments', enforced by DocstringCompletenessScanner of K69: `uv run pytest tests/conventions/docstrings/completeness -n 2`). The one gap of the shared libraries is the __call__ of erp_context/api/middleware/company_context_middleware.py, which raises with no Raises:. (plan change approved by the person, 2026-12-02)

### <a id="k38"></a>K38: Shared libraries and SDK source (logging, metering, outbox, testing, sdk): docstrings and typing

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K19](#k19), [K14](#k14), [K13](#k13), [K21](#k21), [K49](#k49), [K51](#k51), [K53](#k53) | [K41](#k41), [K59](#k59), [K45](#k45) |

**Files** (only this task may change them in its wave):

- `backend/shared/logging/src/`
- `backend/shared/metering/src/`
- `backend/shared/outbox/src/`
- `backend/shared/testing/src/`
- `sdk/src/`

**Done when:** `uv run pytest tests/conventions/docstrings/test_docstring_sections.py tests/conventions/typing/test_annotations.py -n 2` lists no offender under the five src folders; `uv run --package <name> pytest <folder>/tests -n 2` passes for erp-logging, erp-metering, erp-outbox, erp-testing and erp-sdk; `uv run mypy backend/shared/*/src sdk/src` passes.

**Brief:**

Bring the src folders of erp-logging, erp-metering, erp-outbox, erp-testing and the SDK to the docstring rule of D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings': only Google sections after the summary line, details under Notes:, no \f) and to D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md: no Any or object annotation, replaced by JsonValue, precise models, generics or a Protocol). This is acceptance criteria 10 and 11 of docs/tickets/T1.44/TICKET.md. A signature that logging or another third-party base forces, missing from FORCED_ANNOTATIONS of tests/conventions/helpers.py, goes in your result for K19's owner. K49 renamed the files (D579, docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md): work on the new names and rename nothing. Change no behaviour and no public name. Also make every class of the files you own follow AGENT.md 'Logging' as tests/conventions/loggers/test_logger_arguments.py checks it (plan change asked by the person on 2026-12-01): a class outside models that logs takes `logger: Optional[Logger] = None` as its LAST constructor argument and sets `self.logger = logger if logger else getLogger(__name__)` (import Logger and getLogger from logging), or passes logger last to super().__init__; known today: erp_logging's ContextFilter (written with logging.Logger and logging.getLogger), and any breach T1.12 or T1.43 leave behind. `uv run pytest tests/conventions/loggers -n 2` must pass for your files. Also (criterion 28, plan change approved by the person on 2026-12-01): rename every method under an "Internal Helpers Methods" banner of the logging, metering, outbox and testing libraries and the SDK (e.g. erp_testing's StandInHandler: stand_in_server, read_body, send_answer, empty_body, handle_method) so that it starts with an underscore, and every caller with it (move a Pydantic validator above the banners instead of renaming it); `uv run pytest tests/conventions/banners -n 2` lists no breach under your files.

### <a id="k54"></a>K54: CI docstrings and typing: agent_fix, bugs, revisions

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K18](#k18), [K13](#k13), [K21](#k21), [K14](#k14) | [K70](#k70), [K71](#k71) |

**Files** (only this task may change them in its wave):

- `.github/scripts/erp_ci/agent_fix/`
- `.github/scripts/erp_ci/bugs/`
- `.github/scripts/erp_ci/revisions/`

**Done when:** `uv run pytest tests/conventions/docstrings/test_docstring_sections.py tests/conventions/typing/test_annotations.py -n 2` lists no offender under the listed folders; `uv run pytest tests/ci/fix_pull_request tests/ci/fix_test_first tests/ci/product_ticket tests/ci/bug_comment tests/ci/bug_reproduction tests/ci/maintainer_comment tests/ci/record_approval tests/ci/report_revision -n 2` passes, one folder at a time; `uv run ruff check .github/scripts` passes.

**Brief:**

Bring the listed folders of erp_ci to the rules this ticket adds (acceptance criteria 9, 10 and 11 of docs/tickets/T1.44/TICKET.md). The D576 docstring rule (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'): only Google sections after the summary line, every other detail under Notes:, no \f. D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object in an annotation, replaced by erp_ci.models.json_types.JsonTypes.Value or JsonTypes.Object, a precise dataclass, a generic or a Protocol. A forced signature missing from FORCED_ANNOTATIONS of tests/conventions/helpers.py goes in your result for K19's owner. A path of a product file renamed by D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; tables of K48 and K49) follows its new path. Change no behaviour, no printed output and no public name. Follow AGENT.md 'Harness code'. (plan change approved by the person, 2026-12-02: these three folders had no owner.)

### <a id="k60"></a>K60: frontend/devops: entity folders and one module per purpose (D580)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 4 | [K56](#k56) | [K64](#k64), [K36](#k36), [K63](#k63) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/`
- `frontend/devops/tests/`
- `frontend/devops/e2e/`
- `docs/tickets/T1.44/tests-evidences/folders-frontend-devops.yaml`

**Done when:** `uv run pytest tests/conventions/front_ends -n 2` lists no offender under frontend/devops; `pnpm --filter ./frontend/devops run lint`, `run typecheck` and `run test` pass; every Playwright test of frontend/devops/e2e/ is kept and listed by `pnpm --filter ./frontend/devops exec playwright test --list`.

**Brief:**

Apply D580 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md) to frontend/devops: in src/api/, src/components/, src/composables/, src/stores/, src/views/ and src/locales/, every file moves into a sub-folder named after its entity in camelCase (as src/views/agentTeam/ already is), or into shared/ when several entities use it; src/ holds one module per purpose: merge StateBadge.vue (src/components/, src/views/agentTeam/shared/, src/work/), useOnline.ts (src/network/, src/work/), and LoadProgress.vue, OfflineBanner.vue and PlaceholderRows.vue (src/components/ and src/components/states/) into one each, and any other copy FrontEndFolderScanner.duplicate_names reports; every import, route, i18n loader path, unit test (tests/ follows src/) and Playwright test (e2e/ follows the views) follows. Write docs/tickets/T1.44/tests-evidences/folders-frontend-devops.yaml, the `moves:` list ({from, to}) of every moved file. Change no behaviour, no screen and no public prop or test identifier (data-testid, data-state); a merged copy keeps one implementation and the props and identifiers its callers use. Follow AGENT.md 'Front ends' and D407 (docs/specs/06-decisions/technical/d407-front-end.md). (plan change approved by the person, 2026-12-02)

### <a id="k61"></a>K61: frontend/backoffice: entity folders (D580)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 4 | [K56](#k56) | [K64](#k64), [K36](#k36), [K63](#k63), [K81](#k81) |

**Files** (only this task may change them in its wave):

- `frontend/backoffice/src/`
- `frontend/backoffice/tests/`
- `frontend/backoffice/e2e/`
- `docs/tickets/T1.44/tests-evidences/folders-frontend-backoffice.yaml`

**Done when:** `uv run pytest tests/conventions/front_ends -n 2` lists no offender at all; `pnpm --filter ./frontend/backoffice run lint`, `run typecheck` and `run test` pass; every Playwright test of frontend/backoffice/e2e/ is kept and listed by `pnpm --filter ./frontend/backoffice exec playwright test --list`.

**Brief:**

Apply D580 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md) to frontend/backoffice: in src/api/, src/components/, src/composables/, src/stores/, src/views/ and src/locales/, every file moves into a sub-folder named after its entity in camelCase (as src/views/agentTeam/ already is), or into shared/ when several entities use it; src/ holds one module per purpose: merge any copy FrontEndFolderScanner.duplicate_names reports; every import, route, i18n loader path, unit test (tests/ follows src/) and Playwright test (e2e/ follows the views) follows. Write docs/tickets/T1.44/tests-evidences/folders-frontend-backoffice.yaml, the `moves:` list ({from, to}) of every moved file. Change no behaviour, no screen and no public prop or test identifier (data-testid, data-state); a merged copy keeps one implementation and the props and identifiers its callers use. Follow AGENT.md 'Front ends' and D407 (docs/specs/06-decisions/technical/d407-front-end.md). (plan change approved by the person, 2026-12-02)

### <a id="k65"></a>K65: devops service: docstrings, typing and the D578 shape

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K19](#k19), [K14](#k14), [K13](#k13), [K21](#k21), [K15](#k15), [K16](#k16), [K48](#k48), [K51](#k51), [K53](#k53), [K69](#k69) | [K40](#k40), [K57](#k57), [K44](#k44) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/`

**Done when:** `uv run pytest tests/conventions -n 2` and `uv run pytest tests/conventions/docstrings/completeness -n 2` list no offender under backend/devops/src/erp_devops/service/ but a missing unsupported-operations test; `uv run --package devops pytest backend/devops/tests -n 2` passes; `uv run mypy backend/devops/src` and `uv run ruff check backend/devops` pass.

**Brief:**

Part of the split of K27 (plan change approved by the person, 2026-12-02) by layer: this task owns service/ of backend/devops/src/erp_devops only; a finding in another layer goes in your result for its owner (K27 api/, K65 service/, K66 storage/, entities/ and lifecycle/, K67 models/). Leave the closed devops service passing every new rule of tests/conventions/ (acceptance criteria 8 to 19 of docs/tickets/T1.44/TICKET.md), on the files K48 renamed.
- D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'): every endpoint of api/ is an async def, and its docstring is the OpenAPI description, a line \f, then Google sections. No \f elsewhere. In every docstring, only Google sections follow the summary line.
- D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object annotation. For example, the body of UserTicketRepository._post(self, path: str, body: Dict[str, object]) becomes pydantic's JsonValue or a precise model. devops imports no erp_models (D388, docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md, the AGPL boundary).
- D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md): five async operations; get in a service and read in a repository; `_unsupported` returning the error, and `raise self._unsupported("<operation>")` bodies; the logger last; repositories injected and named after their entity; Notes: listing the commands and the unsupported operations. Its bases of erp_devops/entities/ have no __init__.
T1.40 built most of it, so change only what the scanners report, and keep the behaviour and the OpenAPI document (tests/api/test_openapi.py). K40 writes the missing test_unsupported_operations.py files: list them in your result for it. Do not rename any file.

Interface (the tests and the code meet on it): No new module. The services of erp_devops/service/&lt;entity>/&lt;entity>.py and the repositories of erp_devops/storage/&lt;entity>/&lt;entity>.py (D579 names, after K48) keep their public class names and take the D578 shape: BaseService[ResourceT, KeyT, CreateT, ChangeT, QueryT] of erp_devops/entities/services/base.py and BaseRepository[RecordT, KeyT, CreateT, ChangeT, QueryT] of erp_devops/entities/repositories/base.py (no __init__, `_unsupported(self, operation: str) -> SEOperationNotSupportedError`), async create/get/update/delete/list (service) and create/read/update/delete/list (repository), `__init__(..., logger: Optional[Logger] = None)`, each repository an `Optional[<X>Repository] = None` parameter. Endpoints: `async def` with docstring description, `\f`, Google sections. Also make every class of the files you own follow AGENT.md 'Logging' as tests/conventions/loggers/test_logger_arguments.py checks it (plan change asked by the person on 2026-12-01): a class outside models that logs takes `logger: Optional[Logger] = None` as its LAST constructor argument and sets `self.logger = logger if logger else getLogger(__name__)` (import Logger and getLogger from logging), or passes logger last to super().__init__; known today: erp_logging's ContextFilter (written with logging.Logger and logging.getLogger), and any breach T1.12 or T1.43 leave behind. `uv run pytest tests/conventions/loggers -n 2` must pass for your files. Also (plan change approved by the person on 2026-12-01, criterion 27, no redundancy): T1.12 left the runs router building its own application/problem+json answers through `RunProblemBuilder` (api/v1/runs/run_problem_builder.py, renamed by K48), beside devops' `ProblemHandler` family (api/exception_handlers/), which answers from the error catalogue. Fold it in: the runs router raises its errors and lets the registered `ProblemHandler` answer them, each with a code added to devops' error catalogue (conf/catalogs/), keeping the fields at fault in the answer as the handler's body allows; delete `RunProblemBuilder` and its module, and leave no other hand-built problem+json body under backend/devops/src. Also (criterion 28, plan change approved by the person on 2026-12-01): rename every method under an "Internal Helpers Methods" banner of backend/devops/src/erp_devops (e.g. Masker.collect, collect_texts, mask_text, mask_node, mask_with in service/masking/masker.py, YamlCatalog.read_mapping) so that it starts with an underscore, and every caller with it (move a Pydantic validator above the banners instead of renaming it); `uv run pytest tests/conventions/banners -n 2` lists no breach under your files. Every docstring also lists each parameter but self and cls under Args:, has Returns: (or Yields:) when the function returns a value, and Raises: when its own body raises (AGENT.md 'Docstrings and comments', enforced by DocstringCompletenessScanner of K69: `uv run pytest tests/conventions/docstrings/completeness -n 2`).

### <a id="k66"></a>K66: devops storage, entities and lifecycle: docstrings, typing and the D578 shape

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K19](#k19), [K14](#k14), [K13](#k13), [K21](#k21), [K15](#k15), [K16](#k16), [K48](#k48), [K51](#k51), [K53](#k53), [K69](#k69) | [K40](#k40), [K57](#k57), [K44](#k44) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/`
- `backend/devops/src/erp_devops/entities/`
- `backend/devops/src/erp_devops/lifecycle/`

**Done when:** `uv run pytest tests/conventions -n 2` and `uv run pytest tests/conventions/docstrings/completeness -n 2` list no offender under backend/devops/src/erp_devops/storage/, backend/devops/src/erp_devops/entities/, backend/devops/src/erp_devops/lifecycle/ but a missing unsupported-operations test, the D580 findings left to K57 and CopyRepository's extra public methods left to K40; `uv run --package devops pytest backend/devops/tests -n 2` passes; `uv run mypy backend/devops/src` and `uv run ruff check backend/devops` pass.

**Brief:**

Part of the split of K27 (plan change approved by the person, 2026-12-02) by layer: this task owns storage/, entities/ and lifecycle/ of backend/devops/src/erp_devops only; a finding in another layer goes in your result for its owner (K27 api/, K65 service/, K66 storage/, entities/ and lifecycle/, K67 models/). Leave the closed devops service passing every new rule of tests/conventions/ (acceptance criteria 8 to 19 of docs/tickets/T1.44/TICKET.md), on the files K48 renamed.
- D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'): every endpoint of api/ is an async def, and its docstring is the OpenAPI description, a line \f, then Google sections. No \f elsewhere. In every docstring, only Google sections follow the summary line.
- D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object annotation. For example, the body of UserTicketRepository._post(self, path: str, body: Dict[str, object]) becomes pydantic's JsonValue or a precise model. devops imports no erp_models (D388, docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md, the AGPL boundary).
- D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md): five async operations; get in a service and read in a repository; `_unsupported` returning the error, and `raise self._unsupported("<operation>")` bodies; the logger last; repositories injected and named after their entity; Notes: listing the commands and the unsupported operations. Its bases of erp_devops/entities/ have no __init__.
T1.40 built most of it, so change only what the scanners report, and keep the behaviour and the OpenAPI document (tests/api/test_openapi.py). K40 writes the missing test_unsupported_operations.py files: list them in your result for it. Do not rename any file.

Interface (the tests and the code meet on it): No new module. The services of erp_devops/service/&lt;entity>/&lt;entity>.py and the repositories of erp_devops/storage/&lt;entity>/&lt;entity>.py (D579 names, after K48) keep their public class names and take the D578 shape: BaseService[ResourceT, KeyT, CreateT, ChangeT, QueryT] of erp_devops/entities/services/base.py and BaseRepository[RecordT, KeyT, CreateT, ChangeT, QueryT] of erp_devops/entities/repositories/base.py (no __init__, `_unsupported(self, operation: str) -> SEOperationNotSupportedError`), async create/get/update/delete/list (service) and create/read/update/delete/list (repository), `__init__(..., logger: Optional[Logger] = None)`, each repository an `Optional[<X>Repository] = None` parameter. Endpoints: `async def` with docstring description, `\f`, Google sections. Also make every class of the files you own follow AGENT.md 'Logging' as tests/conventions/loggers/test_logger_arguments.py checks it (plan change asked by the person on 2026-12-01): a class outside models that logs takes `logger: Optional[Logger] = None` as its LAST constructor argument and sets `self.logger = logger if logger else getLogger(__name__)` (import Logger and getLogger from logging), or passes logger last to super().__init__; known today: erp_logging's ContextFilter (written with logging.Logger and logging.getLogger), and any breach T1.12 or T1.43 leave behind. `uv run pytest tests/conventions/loggers -n 2` must pass for your files. Also (plan change approved by the person on 2026-12-01, criterion 27, no redundancy): T1.12 left the runs router building its own application/problem+json answers through `RunProblemBuilder` (api/v1/runs/run_problem_builder.py, renamed by K48), beside devops' `ProblemHandler` family (api/exception_handlers/), which answers from the error catalogue. Fold it in: the runs router raises its errors and lets the registered `ProblemHandler` answer them, each with a code added to devops' error catalogue (conf/catalogs/), keeping the fields at fault in the answer as the handler's body allows; delete `RunProblemBuilder` and its module, and leave no other hand-built problem+json body under backend/devops/src. Also (criterion 28, plan change approved by the person on 2026-12-01): rename every method under an "Internal Helpers Methods" banner of backend/devops/src/erp_devops (e.g. Masker.collect, collect_texts, mask_text, mask_node, mask_with in service/masking/masker.py, YamlCatalog.read_mapping) so that it starts with an underscore, and every caller with it (move a Pydantic validator above the banners instead of renaming it); `uv run pytest tests/conventions/banners -n 2` lists no breach under your files. Every docstring also lists each parameter but self and cls under Args:, has Returns: (or Yields:) when the function returns a value, and Raises: when its own body raises (AGENT.md 'Docstrings and comments', enforced by DocstringCompletenessScanner of K69: `uv run pytest tests/conventions/docstrings/completeness -n 2`). Also (plan change approved by the person on 2026-12-02, after wave 4): what tests/conventions/entity_folders/ (D580) reports under your folders is K57's, which runs after you and moves and renames: the files to split into one folder per entity (storage/budgets/ into budget_notice/ and request_budget/), the repository classes that must name their folder's entity (AgentRightRepository and AgentRunRepository in devops_agent_right/ and devops_agent_run/), and the exceptions files named after those families. Leave them and list them in your result for K57. CopyRepository's public methods beyond the five operations (profile, snapshot, saved_copy, append_read, reads), which service/copies/ calls, are K40's: list them for it too.

### <a id="k67"></a>K67: devops models: docstrings and typing

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K19](#k19), [K14](#k14), [K13](#k13), [K21](#k21), [K15](#k15), [K16](#k16), [K48](#k48), [K51](#k51), [K53](#k53), [K69](#k69) | [K40](#k40), [K57](#k57), [K44](#k44) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/models/`

**Done when:** `uv run pytest tests/conventions -n 2` and `uv run pytest tests/conventions/docstrings/completeness -n 2` list no offender under backend/devops/src/erp_devops/models/ but a missing unsupported-operations test; `uv run --package devops pytest backend/devops/tests -n 2` passes; `uv run mypy backend/devops/src` and `uv run ruff check backend/devops` pass.

**Brief:**

Part of the split of K27 (plan change approved by the person, 2026-12-02) by layer: this task owns models/ of backend/devops/src/erp_devops only; a finding in another layer goes in your result for its owner (K27 api/, K65 service/, K66 storage/, entities/ and lifecycle/, K67 models/). Leave the closed devops service passing every new rule of tests/conventions/ (acceptance criteria 8 to 19 of docs/tickets/T1.44/TICKET.md), on the files K48 renamed.
- D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'): every endpoint of api/ is an async def, and its docstring is the OpenAPI description, a line \f, then Google sections. No \f elsewhere. In every docstring, only Google sections follow the summary line.
- D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object annotation. For example, the body of UserTicketRepository._post(self, path: str, body: Dict[str, object]) becomes pydantic's JsonValue or a precise model. devops imports no erp_models (D388, docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md, the AGPL boundary).
- D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md): five async operations; get in a service and read in a repository; `_unsupported` returning the error, and `raise self._unsupported("<operation>")` bodies; the logger last; repositories injected and named after their entity; Notes: listing the commands and the unsupported operations. Its bases of erp_devops/entities/ have no __init__.
T1.40 built most of it, so change only what the scanners report, and keep the behaviour and the OpenAPI document (tests/api/test_openapi.py). K40 writes the missing test_unsupported_operations.py files: list them in your result for it. Do not rename any file.

Interface (the tests and the code meet on it): No new module. The services of erp_devops/service/&lt;entity>/&lt;entity>.py and the repositories of erp_devops/storage/&lt;entity>/&lt;entity>.py (D579 names, after K48) keep their public class names and take the D578 shape: BaseService[ResourceT, KeyT, CreateT, ChangeT, QueryT] of erp_devops/entities/services/base.py and BaseRepository[RecordT, KeyT, CreateT, ChangeT, QueryT] of erp_devops/entities/repositories/base.py (no __init__, `_unsupported(self, operation: str) -> SEOperationNotSupportedError`), async create/get/update/delete/list (service) and create/read/update/delete/list (repository), `__init__(..., logger: Optional[Logger] = None)`, each repository an `Optional[<X>Repository] = None` parameter. Endpoints: `async def` with docstring description, `\f`, Google sections. Also make every class of the files you own follow AGENT.md 'Logging' as tests/conventions/loggers/test_logger_arguments.py checks it (plan change asked by the person on 2026-12-01): a class outside models that logs takes `logger: Optional[Logger] = None` as its LAST constructor argument and sets `self.logger = logger if logger else getLogger(__name__)` (import Logger and getLogger from logging), or passes logger last to super().__init__; known today: erp_logging's ContextFilter (written with logging.Logger and logging.getLogger), and any breach T1.12 or T1.43 leave behind. `uv run pytest tests/conventions/loggers -n 2` must pass for your files. Also (plan change approved by the person on 2026-12-01, criterion 27, no redundancy): T1.12 left the runs router building its own application/problem+json answers through `RunProblemBuilder` (api/v1/runs/run_problem_builder.py, renamed by K48), beside devops' `ProblemHandler` family (api/exception_handlers/), which answers from the error catalogue. Fold it in: the runs router raises its errors and lets the registered `ProblemHandler` answer them, each with a code added to devops' error catalogue (conf/catalogs/), keeping the fields at fault in the answer as the handler's body allows; delete `RunProblemBuilder` and its module, and leave no other hand-built problem+json body under backend/devops/src. Also (criterion 28, plan change approved by the person on 2026-12-01): rename every method under an "Internal Helpers Methods" banner of backend/devops/src/erp_devops (e.g. Masker.collect, collect_texts, mask_text, mask_node, mask_with in service/masking/masker.py, YamlCatalog.read_mapping) so that it starts with an underscore, and every caller with it (move a Pydantic validator above the banners instead of renaming it); `uv run pytest tests/conventions/banners -n 2` lists no breach under your files. Every docstring also lists each parameter but self and cls under Args:, has Returns: (or Yields:) when the function returns a value, and Raises: when its own body raises (AGENT.md 'Docstrings and comments', enforced by DocstringCompletenessScanner of K69: `uv run pytest tests/conventions/docstrings/completeness -n 2`).

### <a id="k39"></a>K39: Typing of the repository's harness tests

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K18](#k18), [K21](#k21), [K17](#k17), [K22](#k22), [K07](#k07), [K08](#k08), [K09](#k09), [K11](#k11) | [K79](#k79) |

**Files** (only this task may change them in its wave):

- `tests/harness/`

**Done when:** `uv run pytest tests/conventions/typing/test_annotations.py -n 2` lists no offender under tests/harness/; `uv run pytest tests/harness -n 2` passes, one folder at a time.

**Brief:**

Replace every Any and object annotation of tests/harness/ (acceptance criterion 11 of docs/tickets/T1.44/TICKET.md; D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md: every existing use is replaced, the harness's included). Use erp_harness.models.json_types.JsonTypes, erp_ci.models.json_types.JsonTypes, precise types or generics. A signature pytest or Python forces, missing from FORCED_ANNOTATIONS of tests/conventions/helpers.py, goes in your result for K19's owner. A fixture or string naming a product file renamed by D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; tables of K48 and K49) follows its new path. Change no assertion's meaning. Tests need no docstrings (AGENT.md, Tests).

### <a id="k40"></a>K40: devops tests: typing and the unsupported-operations tests

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K27](#k27), [K48](#k48), [K53](#k53), [K65](#k65), [K66](#k66), [K67](#k67) | [K57](#k57), [K44](#k44) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/`

**Done when:** `uv run pytest tests/conventions/typing/test_annotations.py tests/conventions/entities tests/conventions/file_names -n 2` lists no offender under backend/devops/ but the CopyRepository and CopyReadService findings left to K57; `uv run --package devops pytest backend/devops/tests -n 2` passes.

**Brief:**

Finish backend/devops/tests/ for this ticket (acceptance criteria 11 and 18 of docs/tickets/T1.44/TICKET.md).
- D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): replace every Any and object annotation, using pydantic's JsonValue or precise types; devops imports no erp_models (D388, docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md).
- D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md): each service and repository with an unsupported operation gets a parametrised test_unsupported_operations.py in the test folder that mirrors it (tests/service/&lt;entity>/, tests/storage/&lt;entity>/), asserting pytest.raises(SEOperationNotSupportedError) for each unsupported operation. Use K27's result for the list.
The test files keep the names K48 gave them (D579, docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md). Respect the five-file limit of a folder: a full folder gets a sub-folder (AGENT.md, File shape). Prefer real objects to mocks (AGENT.md, Tests). Also (criterion 27): rewrite the runs router tests that asserted `RunProblemBuilder`'s bodies so they assert the catalogue answers of `ProblemHandler` (code, status, fields at fault), and delete any test of `RunProblemBuilder`. Also (criterion 28, plan change approved by the person on 2026-12-01): rename every method under an "Internal Helpers Methods" banner of backend/devops/tests (e.g. tests/support/stand_in/stand_in_handler.py's respond) so that it starts with an underscore, and every caller with it (move a Pydantic validator above the banners instead of renaming it); `uv run pytest tests/conventions/banners -n 2` lists no breach under your files. Also (plan change approved by the person on 2026-12-02, after wave 5): write test_unsupported_operations.py for BudgetNoticeRepository, RequestBudgetRepository, ConfigurationRepository, UserTicketRepository and VulnerabilityRepository too, in their tests/storage/&lt;entity>/ folders. CopyRepository's public methods beyond the five operations and CopyReadService.read are K57's, which runs after you: leave backend/devops/src/ unchanged, keep the copy tests on today's names, and list the entities findings on CopyRepository and CopyReadService in your result for K57.

### <a id="k41"></a>K41: Typing of the open packages' tests, and platform's unsupported-operations tests

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K35](#k35), [K34](#k34), [K37](#k37), [K38](#k38), [K21](#k21), [K16](#k16), [K49](#k49), [K53](#k53) | [K58](#k58), [K59](#k59), [K43](#k43), [K44](#k44), [K45](#k45) |

**Files** (only this task may change them in its wave):

- `backend/models/tests/`
- `backend/platform/tests/`
- `backend/shared/config/tests/`
- `backend/shared/context/tests/`
- `backend/shared/country-rules/tests/`
- `backend/shared/entities/tests/`
- `backend/shared/lifecycle/tests/`
- `backend/shared/logging/tests/`
- `backend/shared/metering/tests/`
- `backend/shared/outbox/tests/`
- `backend/shared/testing/tests/`
- `sdk/tests/`

**Done when:** `uv run pytest tests/conventions/typing/test_annotations.py tests/conventions/entities tests/conventions/file_names -n 2` lists no offender under the listed folders; `uv run --package <name> pytest <folder>/tests -n 2` passes for each listed package.

**Brief:**

Finish the tests of the open packages for this ticket (acceptance criteria 11 and 18 of docs/tickets/T1.44/TICKET.md).
- D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): replace every Any and object annotation of the listed tests folders with JsonValue, precise models or generics. A signature pytest forces, missing from FORCED_ANNOTATIONS, goes in your result for K19's owner.
- D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md): each platform service and repository with an unsupported operation gets a parametrised test_unsupported_operations.py in the folder that mirrors it, asserting pytest.raises(SEOperationNotSupportedError). Use K35's result for the list.
The test files keep the names K49 gave them (D579, docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md). Respect the five-file limit of a folder. Prefer real objects to mocks (AGENT.md, Tests). Also (criterion 28, plan change approved by the person on 2026-12-01): rename every method under an "Internal Helpers Methods" banner of the open packages' tests so that it starts with an underscore, and every caller with it (move a Pydantic validator above the banners instead of renaming it); `uv run pytest tests/conventions/banners -n 2` lists no breach under your files.

### <a id="k42"></a>K42: Typing of the repository's CI, infra, layout and conventions tests

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K18](#k18), [K21](#k21), [K24](#k24), [K19](#k19), [K22](#k22), [K47](#k47), [K48](#k48), [K49](#k49) | none |

**Files** (only this task may change them in its wave):

- `tests/ci/`
- `tests/infra/`
- `tests/layout/test_pnpm_workspace.py`
- `tests/layout/test_uv_workspace.py`
- `tests/layout/test_folder_readmes.py`
- `tests/layout/test_readme_quick_start.py`
- `tests/conventions/entrypoints/command_line_scanner.py`
- `tests/conventions/harness/test_harness_scanner.py`
- `tests/conventions/convention_scanner.py`
- `tests/conventions/test_structure.py`
- `tests/conventions/test_layers.py`
- `tests/conventions/test_attribute_names.py`

**Done when:** `uv run pytest tests/conventions/typing/test_annotations.py -n 2` lists no offender under tests/ci/, tests/infra/, tests/layout/ or tests/conventions/; `uv run pytest tests/ci tests/infra tests/layout tests/conventions -n 2` passes, one folder at a time.

**Brief:**

Replace every Any and object annotation of the listed tests (acceptance criterion 11 of docs/tickets/T1.44/TICKET.md; D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md). Use erp_ci.models.json_types.JsonTypes, erp_harness.models.json_types.JsonTypes, JsonValue, precise types or generics. A forced signature missing from FORCED_ANNOTATIONS goes in your result for K19's owner. In the same files, any remaining reading of the old services folder of `backend/services/<service>` (now `backend/<service>`) goes (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md). A fixture, string or import naming a product file renamed by D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; tables of K48 and K49) follows its new path, including every file K48 or K49 listed in its result as changed by move_modules outside its folders. Change no assertion's meaning.

### <a id="k62"></a>K62: AGENT.md: one folder per entity and complete docstring sections

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 5 | [K23](#k23), [K56](#k56), [K69](#k69) | [K82](#k82) |

**Files** (only this task may change them in its wave):

- `AGENT.md`

**Done when:** `grep -n 'one folder per entity\|shared/\|Args:' AGENT.md` shows the new rules in File shape, Front ends, Docstrings and comments and Rules a test enforces; `uv run pytest tests/layout/test_repository_paths.py -n 2` passes on AGENT.md.

**Brief:**

Update AGENT.md with D580 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md, Consequences): File shape gains the one-folder-per-entity rule as D580 words it, Front ends gains the entity sub-folders, shared/ and one-module-per-purpose rule, and Rules a test enforces gains both with their links. 'Docstrings and comments' says that Args: lists every parameter but self and cls, Returns: (or Yields:) goes with every function that returns a value and Raises: with every one whose body raises, and Rules a test enforces gains that rule (tests/conventions/docstrings/completeness/). Keep K23's changes; change nothing else. (plan change approved by the person, 2026-12-02)

### <a id="k64"></a>K64: READMEs of the front ends after the D580 moves

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 5 | [K60](#k60), [K61](#k61) | none |

**Files** (only this task may change them in its wave):

- `frontend/devops/README.md`
- `frontend/devops/.graphify/`
- `frontend/backoffice/README.md`
- `frontend/backoffice/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder frontend/devops` and `python3 .claude/scripts/docs/readmes.py check --folder frontend/backoffice` print nothing.

**Brief:**

Update the READMEs of frontend/devops and frontend/backoffice and redraw their graphs (TKT-29, the readme skill): the structure trees and the How it works links follow the moves of D580 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md; docs/tickets/T1.44/tests-evidences/folders-frontend-devops.yaml and folders-frontend-backoffice.yaml), and the merged modules are named once. Redraw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`. frontend/README.md is a container README: leave it to integrate. (plan change approved by the person, 2026-12-02)

### <a id="k70"></a>K70: CI docstrings: Args, Returns and Raises (agent_fix to github)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K69](#k69), [K24](#k24), [K25](#k25), [K26](#k26), [K54](#k54) | none |

**Files** (only this task may change them in its wave):

- `.github/scripts/erp_ci/__init__.py`
- `.github/scripts/erp_ci/agent_fix/`
- `.github/scripts/erp_ci/agents/`
- `.github/scripts/erp_ci/api/`
- `.github/scripts/erp_ci/bugs/`
- `.github/scripts/erp_ci/changes/`
- `.github/scripts/erp_ci/commands/`
- `.github/scripts/erp_ci/contracts/`
- `.github/scripts/erp_ci/feature_study/`
- `.github/scripts/erp_ci/github/`

**Done when:** `uv run pytest tests/conventions/docstrings -n 2` lists no offender under the listed folders; `uv run ruff check .github/scripts` passes; `uv run pytest tests/ci -n 2` passes, one folder at a time for the folders of the listed code.

**Brief:**

Complete the docstrings of the listed folders: Every docstring also lists each parameter but self and cls under Args:, has Returns: (or Yields:) when the function returns a value, and Raises: when its own body raises (AGENT.md 'Docstrings and comments', enforced by DocstringCompletenessScanner of K69: `uv run pytest tests/conventions/docstrings/completeness -n 2`). Write what is true of the code; change no code, no behaviour and no printed output. Follow AGENT.md 'Harness code' and 'Docstrings and comments' (types in parentheses, British English). (plan change approved by the person, 2026-12-02) Interface: No new module and no signature change: docstrings only, every class, function and signature kept as it is.

### <a id="k71"></a>K71: CI docstrings: Args, Returns and Raises (models to triage)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K69](#k69), [K24](#k24), [K25](#k25), [K26](#k26), [K54](#k54) | none |

**Files** (only this task may change them in its wave):

- `.github/scripts/erp_ci/models/`
- `.github/scripts/erp_ci/pulls/`
- `.github/scripts/erp_ci/releases/`
- `.github/scripts/erp_ci/repository/`
- `.github/scripts/erp_ci/revisions/`
- `.github/scripts/erp_ci/runs/`
- `.github/scripts/erp_ci/spec_checks/`
- `.github/scripts/erp_ci/specs/`
- `.github/scripts/erp_ci/triage/`

**Done when:** `uv run pytest tests/conventions/docstrings -n 2` lists no offender under the listed folders; `uv run ruff check .github/scripts` passes; `uv run pytest tests/ci -n 2` passes, one folder at a time for the folders of the listed code.

**Brief:**

Complete the docstrings of the listed folders: Every docstring also lists each parameter but self and cls under Args:, has Returns: (or Yields:) when the function returns a value, and Raises: when its own body raises (AGENT.md 'Docstrings and comments', enforced by DocstringCompletenessScanner of K69: `uv run pytest tests/conventions/docstrings/completeness -n 2`). Write what is true of the code; change no code, no behaviour and no printed output. Follow AGENT.md 'Harness code' and 'Docstrings and comments' (types in parentheses, British English). Also bring .github/scripts/erp_ci/models/commands/model_importers_command.py to the D576 docstring rule: its 'Usage:' text goes under Notes: (the one offender of test_docstring_sections.py no task owned). (plan change approved by the person, 2026-12-02)

### <a id="k72"></a>K72: Harness docstrings: Args, Returns and Raises

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K69](#k69), [K17](#k17), [K22](#k22), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33) | [K75](#k75), [K78](#k78), [K79](#k79) |

**Files** (only this task may change them in its wave):

- `.claude/scripts/`

**Done when:** `uv run pytest tests/conventions/docstrings -n 2` lists no offender under .claude/; `uv run ruff check .claude` passes; `uv run pytest tests/harness -n 2` passes, one folder at a time.

**Brief:**

Complete the docstrings of the listed folders: Every docstring also lists each parameter but self and cls under Args:, has Returns: (or Yields:) when the function returns a value, and Raises: when its own body raises (AGENT.md 'Docstrings and comments', enforced by DocstringCompletenessScanner of K69: `uv run pytest tests/conventions/docstrings/completeness -n 2`). Write what is true of the code; change no code, no behaviour and no printed output. Follow AGENT.md 'Harness code' and 'Docstrings and comments' (types in parentheses, British English). (plan change approved by the person, 2026-12-02)

### <a id="k73"></a>K73: Entity-folder scanner: the unsupported-operations tests and the request and response schemas

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 6 | [K55](#k55), [K56](#k56) | [K57](#k57), [K58](#k58) |

**Files** (only this task may change them in its wave):

- `tests/conventions/entity_folders/entity_folder_scanner.py`
- `tests/conventions/entity_folders/test_entity_folder_scanner.py`
- `tests/conventions/helpers.py`

**Done when:** `uv run pytest tests/conventions/entity_folders/test_entity_folder_scanner.py -n 2` passes with a case for each of the three fixes; `uv run ruff check tests/conventions` passes.

**Brief:**

(plan change approved by the person on 2026-12-02, after wave 6) Fix the two rules of EntityFolderScanner (K56, D580: docs/specs/06-decisions/technical/d580-one-folder-per-entity.md) that make K57 and K58 unable to pass, test first in test_entity_folder_scanner.py: (1) test_unsupported_operations.py is the file name AGENT.md and EntityWiringScanner.UNSUPPORTED_TESTS require in every service and repository test folder (D578, docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md), so add it to EXEMPT_FILES; (2) in erp_models, schema/requests/ and schema/responses/ are kind folders (AGENT.md, Models library), so the entity is the folder below them (paid_calls, settlements, budget_checks, health_statuses, problems, reservations), never 'request' or 'response'. (3) In tests/conventions/helpers.py, ENTITY_NAMED_FILES names backend/devops/src/erp_devops/models/requests/bug_or_feature_request.py and backend/devops/tests/models/requests/test_bug_or_feature_request.py: K57 moves them to models/bug_or_feature_requests/bug_or_feature_request.py and tests/models/bug_or_feature_requests/test_bug_or_feature_request.py, so name the new paths. The run's fix round wrote most of this already, refused because it touched K55's test file: start from `git apply $(git rev-parse --git-common-dir)/erp/T1.44/refused/002-FIX-K56_K19.patch` (and 001 if 002 lacks a part), then check every change. Nothing else of a file changes. Interface: No new module and no new public name: EntityFolderScanner (tests/conventions/entity_folders/entity_folder_scanner.py) keeps its public methods mixed_entity_folders() and stale_no_entity_folders() and their signatures; only its rules change: test_unsupported_operations.py is one of EXEMPT_FILES, and schema/requests and schema/responses of erp_models are kind folders, so the entity is the folder below them.

### <a id="k57"></a>K57: devops: one folder per entity (D580)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 7 | [K27](#k27), [K40](#k40), [K48](#k48), [K56](#k56), [K65](#k65), [K66](#k66), [K67](#k67), [K73](#k73) | [K74](#k74), [K36](#k36), [K44](#k44), [K63](#k63) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/`
- `backend/devops/tests/`
- `docs/tickets/T1.44/tests-evidences/folders-devops.yaml`

**Done when:** `uv run pytest tests/conventions/entity_folders -n 2` lists no offender under backend/devops, and `uv run pytest tests/conventions/entities -n 2` none but those K74 owns (the services off BaseService and the repository methods beyond the five operations); `uv run pytest tests/conventions/shapes -n 2` lists no misplaced exception under backend/devops; `uv run --package devops pytest backend/devops/tests -n 2` passes; `uv run mypy backend/devops/src` and `uv run ruff check backend/devops` pass; the codemod run again with --check exits 0.

**Brief:**

Apply D580 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md) to backend/devops: every file of src/ and tests/ that EntityFolderScanner (K56) reports moves into the folder of its entity, a domain folder that mixes entities split into sibling folders named after each entity (plural, snake_case), each test file and test folder following its source; nothing else of a file changes. 1. Write {yaml} in the format of ModuleMovePlanReader (`moves:` then `{from: <path>, to: <path>}`, paths from the root, folders allowed). 2. T1.44 has removed the codemod from the tree: run it from its copy on develop, outside the repository, without restoring it: `git archive origin/develop .claude/scripts | tar -x -C <a scratch folder>`, then `python3 <scratch>/.claude/scripts/layout/move_modules.py <repo>/{yaml} --root <repo> --check`, then without --check. It moves the files and rewrites every import. 3. Check with grep that no import, `tests.` helper import or string path still names an old module, and fix what the codemod missed in your folders. A change the codemod makes outside your files is reverted and listed in your result with the rewrite it needs, for the owner of that file. A path listed in tests/conventions/helpers.py (NO_ENTITY_FOLDERS, the entity-named files of D579) that moves goes in your result for K56's owner. Remove the scratch folder at the end (TKT-27). (plan change approved by the person, 2026-12-02) Also (plan change approved by the person on 2026-12-02, after wave 4): besides the moves, rename what tests/conventions/entity_folders/ reports as a class that does not name its folder's entity, with every caller in backend/devops: AgentRightRepository becomes DevopsAgentRightRepository and AgentRunRepository becomes DevopsAgentRunRepository, their SE...StorageError families take the same entity name and their exceptions files are named after the family (devops_agent_right_storage_errors.py, devops_agent_run_storage_errors.py), and storage/budgets/ is split into budget_notice/ and request_budget/ with its tests and exceptions. Nothing else of a file changes. Also (plan change approved by the person on 2026-12-02, after wave 5): finish the copy's storage for D578 and the entities conventions: CopyRepository has five public methods beyond the five operations (profile, snapshot, saved_copy, append_read, reads), called by service/copies/copy_refresh_job.py and copy_read.py. Move the live company source and the audit reads to their own repositories, each in the folder of its entity, with its models in erp_devops/models/ (the devops service keeps its own models, a full folder getting a sub-folder), its exceptions, its parametrised test_unsupported_operations.py and its Notes:; make saved_copy the body of CopyRepository.read; make CopyReadService.read the async get, and update its callers in api/mcp/copy_mcp_server.py and the tests; keep the behaviour, audits included. Then `uv run pytest tests/conventions/entities -n 2` reports nothing under backend/devops. Interface: CopyRepository (the copy's storage) keeps only the five D578 operations async create/read/update/delete/list as its public methods; the live company source (profile, snapshot) and the copy's audit reads (append_read, reads) move to repositories named after their entity, one folder each under storage/ (D580), built on BaseRepository with the five operations; CopyReadService.read becomes async get(run_id, tool, company_id, page=None) -> JsonValue, and api/mcp/copy_mcp_server.py awaits it; CopyRefreshJob keeps its public name and signature. Also (plan change approved by the person on 2026-12-02, after wave 6): your earlier hand-off is saved: start with `git apply $(git rev-parse --git-common-dir)/erp/T1.44/pending/K57.patch` in your worktree when its changes are not in your start tree, and do not redo that work. Then (a) rename the model classes so that each SEInvalid&lt;Model>Exception sits in the exceptions file of its model (AGENT.md, File shape and Exceptions; tests/conventions/shapes misplaced_exceptions lists 41 today): AgentRead, AgentRight, AgentRun and AgentWrite (erp_devops/models/devops_agent_reads|rights|runs|writes/) become DevopsAgentRead, DevopsAgentRight, DevopsAgentRun and DevopsAgentWrite, with every caller in backend/devops. Their SEInvalidAgent...Exception families take the same names, the OpenAPI snapshot backend/devops/tests/api/openapi_before.json takes the new component names (regenerated from app.openapi() with json.dumps(..., sort_keys=True, indent=2), nothing else changed), and frontend/ is not changed (its TypeScript names are its own). (b) K73 fixes the scanner and tests/conventions/helpers.py before you: do not change tests/conventions/. Interface: CopyRepository (the copy's storage) keeps only the five D578 operations async create/read/update/delete/list as its public methods; the live company source (profile, snapshot) and the copy's audit reads (append_read, reads) move to repositories named after their entity, one folder each under storage/ (D580), built on BaseRepository with the five operations; CopyReadService.read becomes async get(run_id, tool, company_id, page=None) -> JsonValue, and api/mcp/copy_mcp_server.py awaits it; CopyRefreshJob keeps its public name and signature. AgentRead, AgentRight, AgentRun and AgentWrite (erp_devops/models/devops_agent_reads|rights|runs|writes/) become DevopsAgentRead, DevopsAgentRight, DevopsAgentRun and DevopsAgentWrite, with every caller in backend/devops. Plan change after wave 7 (approved by the person, 2026-12-02): the work of this brief is done and saved in `$(git rev-parse --git-common-dir)/erp/T1.44/pending/K57.patch` (made without backend/devops/README.md). Start from `git apply` of that patch in your worktree, run the checks of done_when, and hand it off again; do not redo the work. Never touch backend/devops/README.md or backend/devops/.graphify/ (K44's). AuditService, BudgetService, CopyReadService, CostService, DevopsAgentRightsService, DevopsAgentRunService and RunAdmissionService off BaseService, and the methods of BudgetNoticeRepository (add, newest), RequestBudgetRepository (save, latest, history) and DevopsAgentRunRepository (list_all) beyond the five operations, are K74's: leave them and do not list them in blocked_by.

### <a id="k74"></a>K74: devops: the last services on BaseService and repositories on the five operations (D578)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 8 | [K57](#k57) | [K36](#k36), [K44](#k44), [K63](#k63), [K76](#k76) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/`
- `backend/devops/tests/`

**Done when:** `uv run pytest tests/conventions -n 2` lists no offender under backend/devops; `uv run --package devops pytest backend/devops/tests -n 2` passes; `uv run mypy backend/devops/src` and `uv run ruff check backend/devops` pass.

**Brief:**

Plan change after wave 7 (approved by the person, 2026-12-02). Finish D578 in backend/devops (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md; acceptance criterion 19 of docs/tickets/T1.44/TICKET.md: devops is judged by the layer rules of tests/conventions/entities and passes), as AGENT.md, 'Layout', describes every service and repository. `uv run pytest tests/conventions/entities -n 2` reports, after K57: (1) classes_off_their_base: AuditService (service/audit/audit.py), BudgetService (service/budget/budget.py), CopyReadService (service/copy_read/copy_read.py), CostService (service/cost/cost.py), DevopsAgentRightsService (service/devops_agent_rights/devops_agent_rights.py), DevopsAgentRunService (service/devops_agent_run/devops_agent_run.py) and RunAdmissionService (service/run_admission/run_admission.py) do not extend BaseService of erp_devops (the closed edition's own copy, erp_devops/entities, D578 and D388). (2) repositories_with_other_public_methods: BudgetNoticeRepository (storage/budget_notice/budget_notice.py: add, newest), RequestBudgetRepository (storage/request_budget/request_budget.py: save, latest, history) and DevopsAgentRunRepository (storage/devops_agent_run/devops_agent_run.py: list_all). Do: each service extends BaseService (directly, or through a base of erp_devops that does) with the five async operations create, get, update, delete and list, an operation the entity does not support written `raise self._unsupported("<operation>")`; each repository keeps only create, read, update, delete and list as public methods, each extra method folded into the operation that does the same thing (add into create, save into create or update, newest and latest into read, history and list_all into list, with the query a model of erp_devops/models), an operation it does not support written `raise self._unsupported("<operation>")`; every caller in backend/devops (services, routers of api/, jobs, tests) moves to the operation; each service's and repository's Notes: list its commands and its unsupported operations; each gets its parametrised test_unsupported_operations.py beside its tests (the shape of the devops ones K40 wrote). The behaviour of every endpoint stays the same and its tests keep passing. If a class already extends a base that derives from BaseService (AuditingService) and the scanner still reports it, report it in blocked_by for tests/conventions' owner; never work around it. Never touch tests/conventions/, backend/devops/README.md or backend/devops/.graphify/. Interface: No new public module but the query models and test files the conversion needs: AuditService, BudgetService, CopyReadService, CostService, DevopsAgentRightsService, DevopsAgentRunService and RunAdmissionService extend BaseService of erp_devops with async create, get, update, delete and list (CopyReadService.get(run_id, tool, company_id, page=None) -> JsonValue keeps its signature); BudgetNoticeRepository, RequestBudgetRepository and DevopsAgentRunRepository have only async create, read, update, delete and list as public methods; every class keeps its name and module path.

### <a id="k58"></a>K58: erp_models: one folder per entity (D580), imports rewritten in every importer

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 7 | [K34](#k34), [K41](#k41), [K49](#k49), [K56](#k56), [K73](#k73) | [K59](#k59), [K36](#k36), [K43](#k43) |

**Files** (only this task may change them in its wave):

- `backend/models/src/`
- `backend/models/tests/`
- `backend/platform/`
- `backend/shared/`
- `sdk/`
- `docs/tickets/T1.44/tests-evidences/folders-models.yaml`

**Done when:** `uv run pytest tests/conventions/entity_folders -n 2` lists no offender under backend/models; `uv run --package erp-models pytest backend/models/tests -n 2` passes (the package name of backend/models/pyproject.toml); `uv run mypy backend/models/src backend/platform/src backend/shared/*/src sdk/src` passes; the codemod run again with --check exits 0.

**Brief:**

Apply D580 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md) to backend/models (erp_models): every file of src/ and tests/ that EntityFolderScanner (K56) reports moves into the folder of its entity, a domain folder that mixes entities split into sibling folders named after each entity (plural, snake_case), each test file and test folder following its source; nothing else of a file changes. 1. Write {yaml} in the format of ModuleMovePlanReader (`moves:` then `{from: <path>, to: <path>}`, paths from the root, folders allowed). 2. T1.44 has removed the codemod from the tree: run it from its copy on develop, outside the repository, without restoring it: `git archive origin/develop .claude/scripts | tar -x -C <a scratch folder>`, then `python3 <scratch>/.claude/scripts/layout/move_modules.py <repo>/{yaml} --root <repo> --check`, then without --check. It moves the files and rewrites every import. 3. Check with grep that no import, `tests.` helper import or string path still names an old module, and fix what the codemod missed in your folders. A change the codemod makes outside your files is reverted and listed in your result with the rewrite it needs, for the owner of that file. A path listed in tests/conventions/helpers.py (NO_ENTITY_FOLDERS, the entity-named files of D579) that moves goes in your result for K56's owner. Remove the scratch folder at the end (TKT-27). The importers of erp_models in backend/platform, backend/shared and sdk are your files for the import rewrites only; their own folders move in K59. backend/models/importers.yaml is derived: the integration writes it again. (plan change approved by the person, 2026-12-02) Also (plan change approved by the person on 2026-12-02, after wave 6): your earlier hand-off is saved: start with `git apply $(git rev-parse --git-common-dir)/erp/T1.44/refused/003-K58.patch` (or $(git rev-parse --git-common-dir)/erp/T1.44/pending/K58.patch) in your worktree, then revert its change to backend/models/README.md: no README.md and no .graphify/ is yours, they are K43's, so list the old module paths they still name in your result. K73 fixes the scanner for schema/requests and schema/responses before you: do not change tests/conventions/. Nothing else of a file changes.

### <a id="k59"></a>K59: platform, shared libraries and SDK: one folder per entity (D580)

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 8 | [K58](#k58), [K35](#k35), [K37](#k37), [K38](#k38), [K41](#k41) | [K36](#k36), [K43](#k43), [K44](#k44), [K45](#k45), [K63](#k63), [K77](#k77) |

**Files** (only this task may change them in its wave):

- `backend/platform/`
- `backend/shared/`
- `sdk/`
- `docs/tickets/T1.44/tests-evidences/folders-open.yaml`

**Done when:** `uv run pytest tests/conventions/entity_folders -n 2` lists no offender at all; each package of backend/platform, backend/shared and sdk passes its pytest from its own tests/ folder, one at a time; `uv run mypy backend/platform/src backend/shared/*/src sdk/src` passes; the codemod run again with --check exits 0.

**Brief:**

Apply D580 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md) to backend/platform, every library of backend/shared and sdk: every file of src/ and tests/ that EntityFolderScanner (K56) reports moves into the folder of its entity, a domain folder that mixes entities split into sibling folders named after each entity (plural, snake_case), each test file and test folder following its source; nothing else of a file changes. 1. Write {yaml} in the format of ModuleMovePlanReader (`moves:` then `{from: <path>, to: <path>}`, paths from the root, folders allowed). 2. T1.44 has removed the codemod from the tree: run it from its copy on develop, outside the repository, without restoring it: `git archive origin/develop .claude/scripts | tar -x -C <a scratch folder>`, then `python3 <scratch>/.claude/scripts/layout/move_modules.py <repo>/{yaml} --root <repo> --check`, then without --check. It moves the files and rewrites every import. 3. Check with grep that no import, `tests.` helper import or string path still names an old module, and fix what the codemod missed in your folders. A change the codemod makes outside your files is reverted and listed in your result with the rewrite it needs, for the owner of that file. A path listed in tests/conventions/helpers.py (NO_ENTITY_FOLDERS, the entity-named files of D579) that moves goes in your result for K56's owner. Remove the scratch folder at the end (TKT-27). (plan change approved by the person, 2026-12-02)

### <a id="k36"></a>K36: Rewrite the documents of the done tickets

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 9 | [K22](#k22), [K48](#k48), [K49](#k49), [K57](#k57), [K58](#k58), [K59](#k59), [K60](#k60), [K61](#k61), [K74](#k74) | [K75](#k75), [K63](#k63) |

**Files** (only this task may change them in its wave):

- `docs/tickets/T1.44/tests-evidences/retired-paths.yaml`
- `docs/tickets/`

**Done when:** the command run again with --check exits 0; `python3 .claude/scripts/tickets/ticket_refs.py check`, `python3 .claude/skills/ticket/scripts/check_ticket.py` and `python3 .claude/scripts/tickets/ticket_tree.py docs` print nothing on every done ticket; `uv run pytest tests/layout/test_repository_paths.py -n 2` passes.

**Brief:**

Run the rewrite (acceptance criteria 3 and 23 of docs/tickets/T1.44/TICKET.md). The sources are D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consequences': T1.44 rewrites the documents of the done tickets, so that their check scripts still print nothing) and D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md: the renamed paths are moved paths, rewritten like the others).
(1) Write docs/tickets/T1.44/tests-evidences/retired-paths.yaml, the `moves:` mapping, old to new, of every file path and dotted module that was moved:
- by T1.38 and T1.40 to T1.43, read from git (`git log --diff-filter=R -M --name-status` over their commits on origin/develop, and the dotted names derived from those paths);
- by K48 and K49, read from docs/tickets/T1.44/tests-evidences/renames-devops.yaml and renames-open.yaml, each file and folder path with its dotted module and its `tests.` module.
RetiredLines already handles the move of the services folder `backend/services/<service>` (now `backend/<service>`).
(2) List the done tickets: every folder of docs/tickets/ but T1.44 and the open tickets that `python3 .claude/scripts/tickets/tickets.py list` prints.
(3) Run `python3 .claude/scripts/layout/rewrite_ticket_documents.py --moves docs/tickets/T1.44/tests-evidences/retired-paths.yaml --ticket <ID> ...` over them.
Change only the documents of done tickets, never those of an open ticket. A link to a file deleted since, rather than moved, is left as it is: list each one you meet in your result. The moves of D580 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md) are moved paths too (plan change approved by the person, 2026-12-02): add those of docs/tickets/T1.44/tests-evidences/folders-devops.yaml, folders-models.yaml, folders-open.yaml, folders-frontend-devops.yaml and folders-frontend-backoffice.yaml to retired-paths.yaml (file and folder paths, and for Python their dotted modules and `tests.` modules).

### <a id="k43"></a>K43: READMEs of erp-models, config, context, country-rules, entities, lifecycle

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 9 | [K34](#k34), [K37](#k37), [K41](#k41), [K58](#k58), [K59](#k59) | none |

**Files** (only this task may change them in its wave):

- `backend/models/README.md`
- `backend/models/.graphify/`
- `backend/shared/config/README.md`
- `backend/shared/config/.graphify/`
- `backend/shared/context/README.md`
- `backend/shared/context/.graphify/`
- `backend/shared/country-rules/README.md`
- `backend/shared/country-rules/.graphify/`
- `backend/shared/entities/README.md`
- `backend/shared/entities/.graphify/`
- `backend/shared/lifecycle/README.md`
- `backend/shared/lifecycle/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder <folder>` prints nothing for backend/models, backend/shared/config, backend/shared/context, backend/shared/country-rules, backend/shared/entities and backend/shared/lifecycle.

**Brief:**

Update the READMEs of the listed packages and redraw their graphs (TKT-29, the `readme` skill; acceptance criteria 5 and 24 of docs/tickets/T1.44/TICKET.md). Every file and module path follows the D579 renames (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; docs/tickets/T1.44/tests-evidences/renames-open.yaml): for example erp_entities/service/base.py, erp_context/api/problems/problem.py, erp_context/service/rights/rights.py. The structure trees, the 'How it works' steps and their links follow. Business logic: the D578 shape of the bases (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md), the typing of D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md) and the docstrings of D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), where they apply. Redraw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`. backend/README.md and backend/shared/README.md are container folders: integrate redraws them, so leave them alone. Every path also follows the moves of D580 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md; docs/tickets/T1.44/tests-evidences/folders-models.yaml and folders-open.yaml) (plan change approved by the person, 2026-12-02). Also (plan change approved by the person on 2026-12-02, after wave 6): K58 moved erp_models by entity (D580); the READMEs name the new modules, among them erp_models.events.usage_events.usage_event, erp_models.errors.error_catalogs.error_catalog, erp_models.errors.error_code_entries.error_code_entry, erp_models.schema.requests.paid_calls.paid_call, erp_models.money.money.money.Money, erp_models.money.money.exceptions, erp_models.configuration.config_sections.exceptions and erp_models.paging.cursor_pages.cursor_page; take the full list from K58's result and docs/tickets/T1.44/tests-evidences/folders-models.yaml.

### <a id="k44"></a>K44: READMEs of devops and platform

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 9 | [K27](#k27), [K40](#k40), [K35](#k35), [K41](#k41), [K57](#k57), [K59](#k59), [K65](#k65), [K66](#k66), [K67](#k67), [K74](#k74) | [K63](#k63), [K76](#k76), [K80](#k80) |

**Files** (only this task may change them in its wave):

- `backend/devops/README.md`
- `backend/devops/.graphify/`
- `backend/platform/README.md`
- `backend/platform/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/devops` and `python3 .claude/scripts/docs/readmes.py check --folder backend/platform` print nothing.

**Brief:**

Update the READMEs of backend/devops and backend/platform and redraw their graphs (TKT-29, the `readme` skill; acceptance criteria 5 and 24 of docs/tickets/T1.44/TICKET.md). Every file and module path follows the D579 renames (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; docs/tickets/T1.44/tests-evidences/renames-devops.yaml and renames-open.yaml): service/&lt;entity>/&lt;entity>.py, storage/&lt;entity>/&lt;entity>.py, erp_devops/entities/services/base.py and erp_devops/entities/repositories/base.py. The structure trees and the 'How it works' links follow. Business logic: the async endpoints and \f docstrings of D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), the D578 shape (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md) with each edition's own 405 handler, and the typing of D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md). Redraw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`. backend/README.md is a container README: leave it to integrate. Every path also follows the moves of D580 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md; docs/tickets/T1.44/tests-evidences/folders-devops.yaml and folders-open.yaml) (plan change approved by the person, 2026-12-02).

### <a id="k45"></a>K45: READMEs of logging, metering, outbox, testing and the SDK

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 9 | [K38](#k38), [K41](#k41), [K59](#k59) | none |

**Files** (only this task may change them in its wave):

- `backend/shared/logging/README.md`
- `backend/shared/logging/.graphify/`
- `backend/shared/metering/README.md`
- `backend/shared/metering/.graphify/`
- `backend/shared/outbox/README.md`
- `backend/shared/outbox/.graphify/`
- `backend/shared/testing/README.md`
- `backend/shared/testing/.graphify/`
- `sdk/README.md`
- `sdk/.graphify/`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder <folder>` prints nothing for backend/shared/logging, backend/shared/metering, backend/shared/outbox, backend/shared/testing and sdk.

**Brief:**

Update the READMEs of the listed packages and redraw their graphs (TKT-29, the `readme` skill; acceptance criteria 5 and 24 of docs/tickets/T1.44/TICKET.md). Every file and module path follows the D579 renames (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; docs/tickets/T1.44/tests-evidences/renames-open.yaml): erp_outbox/storage/outbox.py, erp_outbox/storage/sqlite/sqlite_outbox.py, erp_metering/storage/servers/metering_server.py. The structure trees and the 'How it works' links follow. Business logic: the typing of D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md) and the docstrings of D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), where they apply. Redraw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`. Every path also follows the moves of D580 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md; docs/tickets/T1.44/tests-evidences/folders-open.yaml) (plan change approved by the person, 2026-12-02).

### <a id="k75"></a>K75: Dead-path scanner: skip downloaded Terraform providers, keep T1.44's own record of the move

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 10 | [K36](#k36), [K72](#k72) | [K63](#k63) |

**Files** (only this task may change them in its wave):

- `.claude/scripts/erp_harness/layout/paths/repository_paths.py`
- `tests/layout/test_repository_paths.py`

**Done when:** `uv run pytest tests/layout/test_repository_paths.py -n 2` passes but for test_the_repository_names_no_dead_path, which reports none of the 9 problems above; `uv run ruff check .claude/scripts/erp_harness/layout tests/layout` passes; `uv run pytest tests/conventions -n 2` lists no offender in these two files.

**Brief:**

Plan change after wave 9 (approved by the person, 2026-12-03). `uv run pytest tests/layout/test_repository_paths.py -n 2` (test_the_repository_names_no_dead_path) reports, in a local checkout: (1) 5 links in the READMEs of the Terraform providers that `terraform init` downloads under infra/terraform/**/.terraform/ (git-ignored by infra/terraform/.gitignore, third-party, never in CI); (2) 4 lines of T1.44's own documents that name the services folder D576 retired (RetiredLines.RETIRED_PATHS of retired_lines.py): docs/tickets/T1.44/TICKET.md:65, PROGRESS.md:46 (an event row, written only by progress.py event, TKT-10) and tests-evidences/planner-facts.md:9 and :20. T1.44 is the ticket that makes the move (D576), so its folder records it, as the D576 page does. Do, in RepositoryPaths: add ".terraform" to SKIPPED_PARTS (never entered, as node_modules); add "docs/tickets/T1.44/" to RETIRED_KEPT, with its Attributes: line saying why, and let an entry ending in "/" keep every file below that folder; nothing else changes. Tests first, in tests/layout/test_repository_paths.py, beside the node_modules and D576 ones: a dead link in a README under a .terraform folder is not reported; a line of docs/tickets/T1.44/PROGRESS.md naming that retired path is not reported; the same line in another ticket's document still is. Follow AGENT.md 'Harness code' and 'Docstrings and comments'. Interface: RepositoryPaths of erp_harness.layout.paths.repository_paths keeps its name, module path and public methods; SKIPPED_PARTS also holds ".terraform"; RETIRED_KEPT also holds "docs/tickets/T1.44/", and an entry ending in "/" keeps every file below that folder.

### <a id="k63"></a>K63: Design pages after the D580 moves

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 11 | [K20](#k20), [K57](#k57), [K59](#k59), [K60](#k60), [K61](#k61), [K74](#k74), [K44](#k44), [K36](#k36), [K75](#k75) | [K82](#k82) |

**Files** (only this task may change them in its wave):

- `docs/technical/architecture/service-and-repository-layers.md`
- `docs/technical/architecture/repository-layout.md`
- `docs/technical/architecture/backend.md`
- `docs/technical/data/data-model.md`
- `backend/devops/README.md`
- `backend/platform/README.md`
- `packs/countries/README.md`
- `docs/technical/architecture/frontend.md`

**Done when:** `uv run pytest tests/layout/test_repository_paths.py -n 2` passes, test_the_repository_names_no_dead_path included.

**Brief:**

Bring the four design pages K20 updated to D580 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md): every file or folder path they name follows the moves of docs/tickets/T1.44/tests-evidences/folders-devops.yaml, folders-models.yaml, folders-open.yaml, folders-frontend-devops.yaml and folders-frontend-backoffice.yaml, and docs/technical/architecture/repository-layout.md states the one-folder-per-entity rule of the back end and the front ends, with the tests that enforce it. Keep K20's changes. (plan change approved by the person, 2026-12-02) Plan change after wave 9 (approved by the person, 2026-12-03): the test scans the whole repository; after K75 the only problems left are 10 links to files D580 moved, which this task also fixes, each to the file's path on disk (find it with `git ls-files`; never invent one, and drop a link whose file is gone): backend/devops/README.md (src/erp_devops/api/v1/runs/devops_agent_run_router.py, src/erp_devops/models/runs/devops_agent_run.py, src/erp_devops/models/rights/devops_agent_right.py), backend/platform/README.md (../models/src/erp_models/configuration/platform_config.py, ../models/src/erp_models/schema/responses/health/health_status.py, ../models/src/erp_models/schema/responses/problems/problem_details.py), packs/countries/README.md (../../backend/shared/country-rules/src/erp_country_rules/storage/packs/country_pack_repository.py, ../../backend/shared/country-rules/src/erp_country_rules/service/rules/country_rules.py) and docs/technical/architecture/frontend.md (../../../frontend/backoffice/tests/api/platformClient.test.ts, ../../../frontend/backoffice/src/stores/errors.ts). Change only those links in those four files; never touch a .graphify/ folder.

### <a id="k76"></a>K76: Devops exceptions packages export their exceptions, and devops imports sit under their own group

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 12 | [K44](#k44), [K74](#k74) | none |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/`
- `backend/devops/tests/models/triage/test_triage.py`

**Done when:** `uv run pytest tests/conventions/exceptions tests/conventions/imports -n 2` lists no offender under backend/devops; `uv run --package erp-devops pytest backend/devops/tests -n 2` passes; `uv run ruff check backend/devops` passes.

**Brief:**

Plan change after verify (approved by the person, 2026-12-03). `uv run pytest tests/conventions/exceptions/test_exception_conventions.py` (test_every_exceptions_package_exports_its_exceptions_in_a_sorted_all) lists 66 exceptions packages of backend/devops/src/erp_devops whose `__init__.py` is empty or incomplete since the D580 split, among them models/budgets_configs/exceptions/__init__.py, models/reads/exceptions/__init__.py (line 83, eight names missing), service/budget/exceptions/__init__.py and storage/config/exceptions/__init__.py. Give each one the re-exports of its grouped files and a sorted `__all__`, as AGENT.md 'Exceptions' says. `uv run pytest tests/conventions/imports/test_import_groups.py` also lists imports under the comment of another group in these files of backend/devops: api/dependencies.py, api/exception_handlers/problem_handler.py, api/v1/budgets/budgets_router.py, api/v1/costs/costs_router.py, api/v1/quality/quality_router.py, lifecycle/factories/copy_refresh_job_factory.py, lifecycle/jobs/copy_refresh_job.py, models/bug_or_feature_requests/bug_or_feature_request.py, models/devops_agent_reads/devops_agent_read.py, models/intake/intake_submission.py, models/kpi_figures/kpi_figure.py, models/masked_screenshots/masked_screenshot.py, models/request_costs/request_costs.py, models/request_costs_pages/request_costs_page.py, models/triage/triage.py, models/triage_targets_configs/triage_targets_config.py, quality/evaluation_set_builder.py, quality/kpi_calculator.py, service/audit/audit.py, service/devops_agent_rights/devops_agent_rights.py, service/devops_agent_run/devops_agent_run.py, wiring/copy_services.py, and tests/models/triage/test_triage.py. Move each import under its own group comment (AGENT.md 'Imports': a workspace package erp_* is first-party). No behaviour changes. Follow AGENT.md and AGENT.md 'Harness code' where it applies; touch only the files of this task, and report any other file in blocked_by. Interface: No public name changes: every exception stays importable from its exceptions package, now through a sorted `__all__`.

### <a id="k77"></a>K77: Runnable and AsyncRunnable share a base class

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 12 | [K37](#k37), [K59](#k59) | none |

**Files** (only this task may change them in its wave):

- `backend/shared/lifecycle/src/erp_lifecycle/runnables/`
- `backend/shared/lifecycle/tests/`
- `backend/shared/lifecycle/README.md`
- `backend/shared/lifecycle/.graphify/`

**Done when:** `uv run pytest tests/conventions/shared_names -n 2` passes; `uv run --package erp-lifecycle pytest backend/shared/lifecycle/tests -n 2` passes; `uv run mypy backend/shared/lifecycle/src` passes; `python3 .claude/scripts/docs/readmes.py check` prints nothing for backend/shared/lifecycle.

**Brief:**

Plan change after verify (approved by the person, 2026-12-03). Corrected after its first try (approved by the person, 2026-12-03): **BaseService and BaseRepository of erp_entities keep no `__init__`**, as D578 rules ("A base has no `__init__`"), and tests/conventions/entities/wiring enforces; K83 fixes the logger convention test instead. Do not touch backend/shared/entities. `uv run pytest tests/conventions/shared_names/test_shared_names.py`: Runnable and AsyncRunnable of erp_lifecycle/runnables share initialize, run, close and execute but no base class, which AGENT.md 'File shape' requires ('Classes of one layer that share a public method name share a base class'); T1.44 removed the exemption that hid it. Add one abstract base class both subclass, in erp_lifecycle/runnables/ (the folder is about no entity, so the file may be base_runnable.py); it may hold only the logger constructor, since a sync and an async method cannot override each other under mypy; record its name as an assumption. Neither class changes its public methods or signatures. Tests first: a test that Runnable and AsyncRunnable share the new base. Update the README and redraw the graph (`python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/lifecycle`, TKT-29). Follow AGENT.md and AGENT.md 'Harness code' where it applies; touch only the files of this task, and report any other file in blocked_by. Interface: Runnable and AsyncRunnable keep their names, modules and public methods, and subclass one new abstract base of erp_lifecycle.runnables. BaseService and BaseRepository do not change.

### <a id="k78"></a>K78: Harness and CI scripts: every import under its own group comment

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 12 | [K33](#k33), [K72](#k72) | none |

**Files** (only this task may change them in its wave):

- `.claude/scripts/erp_harness/`
- `.github/scripts/erp_ci/`

**Done when:** `uv run pytest tests/conventions/imports -n 2` lists no offender under .claude/scripts or .github/scripts; `uv run ruff check .claude .github` passes.

**Brief:**

Plan change after verify (approved by the person, 2026-12-03). `uv run pytest tests/conventions/imports/test_import_groups.py` lists imports under the comment of another group in about 40 files of .claude/scripts/erp_harness (checks/ticket_verifier.py with 17, github/board/board.py with 7, hooks/commands/check_touched_command.py and hooks/touched/touched_checks_runner.py with 8 each, hooks/git_guard/git_guard.py, hooks/role_guard/role_guard.py, hooks/ownership/ownership_guard.py, hooks/touched/selection/, and single lines in github/, team/, tickets/, repair/ and verification/) and of .github/scripts/erp_ci (agent_fix/, bugs/, revisions/, spec_checks/, specs/feature/). Run the test for the full list, and fix every file it lists under .claude/scripts and .github/scripts (about 40 files, not only ticket_verifier.py). Move each import under its own group comment, as AGENT.md 'Imports' says (erp_harness and erp_ci are first-party); after `ruff check --fix`, check that each comment still heads its own group. No behaviour changes. Follow AGENT.md and AGENT.md 'Harness code' where it applies; touch only the files of this task, and report any other file in blocked_by. Interface: No public name or behaviour changes in erp_harness or erp_ci.

### <a id="k79"></a>K79: tests/harness setups follow D576 and the json_types tests no longer clash

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 12 | [K39](#k39), [K72](#k72) | none |

**Files** (only this task may change them in its wave):

- `tests/harness/`

**Done when:** `uv run pytest tests/harness -n 2` passes but for tests/harness/rules/test_rules_index.py, which K82 fixes; `uv run pytest tests/conventions/imports -n 2` lists no offender under tests/harness; `uv run ruff check tests/harness` passes.

**Brief:**

Plan change after verify (approved by the person, 2026-12-03). Fix the tests/harness failures T1.44 left, in the tests only, never in .claude/scripts: (1) tests/harness/json_types/test_json_types.py and tests/ci/json_types/test_json_types.py share a basename, so pytest stops on 'import file mismatch' for the whole run; rename the harness one to test_harness_json_types.py (keep tests/ci untouched). (2) The fake services the tests build need a Dockerfile, since BackendLayout finds a service as a backend/&lt;name>/ folder holding one (D576): checks/runs/test_checks_python.py (test_mypy_reads_every_package_source_folder, test_a_shared_change_runs_the_tests_of_every_package), checks/test_checks.py (test_a_missing_module_of_the_project_is_the_code_s_fault_not_the_environment_s, erp_sales.api), checks/failures/test_checks_environment.py, checks/runs/test_checks_harness_python.py (StopIteration). (3) The repositories the tests copy lack the package erp_harness.models ('No module named erp_harness.models' from checks.py): checks/derived/test_checks_derived.py, checks/pre_push/test_checks_reuse.py and test_checks_onto_develop.py (IndexError in verify), checks/moves/test_checks_empty_folders.py and tickets/file_lock/test_tickets_file_lock_derived.py; fix their shared helpers so the copy holds every package the harness imports. (4) guard_ownership/test_guard_ownership.py writes under backend/services/orders/, which no role owns any more: use backend/&lt;service>/ paths. (5) Move the imports listed by `uv run pytest tests/conventions/imports/test_import_groups.py` under tests/harness to their own group. Do not change tests/harness/rules: the budget is met by K82. Run each file one at a time. Follow AGENT.md and AGENT.md 'Harness code' where it applies; touch only the files of this task, and report any other file in blocked_by. Interface: Test files only; tests/harness/json_types/test_json_types.py becomes tests/harness/json_types/test_harness_json_types.py.

### <a id="k80"></a>K80: Two convention tests follow D580 and D576

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 12 | [K12](#k12), [K06](#k06), [K44](#k44) | none |

**Files** (only this task may change them in its wave):

- `tests/conventions/layouts/test_transition_removed.py`
- `tests/conventions/entities/wiring/test_entity_wiring_scanner.py`

**Done when:** `uv run pytest tests/conventions/layouts tests/conventions/entities -n 2` passes; `uv run ruff check tests/conventions` passes.

**Brief:**

Plan change after verify (approved by the person, 2026-12-03). (1) tests/conventions/layouts/test_transition_removed.py, test_the_entity_named_files_are_the_four_of_d579: its ENTITY_FILES still names backend/devops/src/erp_devops/models/requests/bug_or_feature_request.py and backend/devops/tests/models/requests/test_bug_or_feature_request.py, which D580 moved to models/bug_or_feature_requests/ (as ENTITY_NAMED_FILES of tests/conventions/helpers.py already says): use the new paths. (2) tests/conventions/entities/wiring/test_entity_wiring_scanner.py, test_a_service_of_the_old_layout_is_checked_too: it builds backend/services/stock and expects one offender, but D576 retired that layout and no code reads it any more (CLAUDE.md 'Layout'). Remove that test; keep every other test. Follow AGENT.md and AGENT.md 'Harness code' where it applies; touch only the files of this task, and report any other file in blocked_by. Interface: Test files only.

### <a id="k81"></a>K81: Back-office e2e tests read the catalogues where D580 moved them

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 12 | [K61](#k61) | none |

**Files** (only this task may change them in its wave):

- `frontend/backoffice/e2e/accessibility/keyboard.e2e.ts`
- `frontend/backoffice/e2e/preferences/language.e2e.ts`

**Done when:** `pnpm --filter ./frontend/backoffice run lint` and `run typecheck` pass; `grep -rn "'locales', \`" frontend/backoffice/e2e` names no path outside locales/shared; the back-office Playwright suite no longer fails on en.json or fr.json.

**Brief:**

Plan change after verify (approved by the person, 2026-12-03). D580 moved the back-office catalogues to frontend/backoffice/src/locales/shared/en.json and fr.json. Two e2e files still read src/locales/&lt;language>.json, so Playwright fails: keyboard.e2e.ts line 16 (`join(testDir, '..', 'src', 'locales', `${language}.json`)`) and language.e2e.ts lines 16-17 (loadCatalogue, `resolve(process.cwd(), 'src', 'locales', ...)`). Point both at src/locales/shared/&lt;language>.json. Nothing else changes. Follow AGENT.md and AGENT.md 'Harness code' where it applies; touch only the files of this task, and report any other file in blocked_by. Interface: Test files only.

### <a id="k82"></a>K82: AGENT.md fits the budget of what every session loads

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 12 | [K23](#k23), [K62](#k62), [K63](#k63) | none |

**Files** (only this task may change them in its wave):

- `AGENT.md`
- `docs/technical/architecture/conventions.md`
- `docs/technical/architecture/README.md`
- `docs/technical/architecture/service-and-repository-layers.md`

**Done when:** `uv run pytest tests/harness/rules -n 2` passes; every link of the moved text resolves (`python3 .claude/scripts/tickets/ticket_refs.py --ticket T1.44 check` prints nothing).

**Brief:**

Plan change after verify (approved by the person, 2026-12-03). `uv run pytest tests/harness/rules/test_rules_index.py` (test_what_every_session_loads_stays_under_its_budget) fails: CLAUDE.md, AGENT.md and .claude/rules/tickets.md weigh 54,271 bytes, over ALWAYS_LOADED_BUDGET 48,500 of tests/harness/rules/helpers.py; AGENT.md is 38,913. The person chose to trim AGENT.md and keep the budget. Do: (1) move the list of AGENT.md's section 'Rules a test enforces' (about 5,400 bytes) to a new page docs/technical/architecture/conventions.md, word for word, with its links rewritten for the new folder; keep the heading '## Rules a test enforces' in AGENT.md with one sentence and a link to that page, so every link to #rules-a-test-enforces still works; (2) if still over, move the bullet list under 'One service and one repository per entity' of AGENT.md 'Layout' into docs/technical/architecture/service-and-repository-layers.md, where it is not already, keeping one sentence and the link in AGENT.md; (3) list the new page in docs/technical/architecture/README.md. Change no rule's meaning, and leave CLAUDE.md and .claude/rules/tickets.md alone. Plain British English, no em dashes. Follow AGENT.md and AGENT.md 'Harness code' where it applies; touch only the files of this task, and report any other file in blocked_by. Interface: AGENT.md keeps every section heading; the full list of the rules a test enforces is in docs/technical/architecture/conventions.md.

### <a id="k83"></a>K83: The logger convention test accepts the D578 bases

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 12 | [K51](#k51), [K16](#k16) | none |

**Files** (only this task may change them in its wave):

- `tests/conventions/loggers/`

**Done when:** `uv run pytest tests/conventions/loggers tests/conventions/entities -n 2` passes; `uv run ruff check tests/conventions/loggers` passes.

**Brief:**

Plan change after verify (approved by the person, 2026-12-03). `uv run pytest tests/conventions/loggers/test_logger_arguments.py` reports backend/shared/entities/src/erp_entities/service/base.py:14 BaseService and storage/base.py:13 BaseRepository: 'a class that logs without its own __init__ needs a scanned subclass that takes the logger'. D578 rules that these two bases have no `__init__` (each service and repository sets its logger in its own constructor), and tests/conventions/entities/wiring/entity_wiring_scanner.py enforces it (BASE_NAMES, 'must define no constructor'). Their subclasses live in other packages (backend/devops), which LoggerArgumentScanner does not count. Change LoggerArgumentScanner so that a class that logs without its own `__init__` is no breach when a subclass in any scanned package takes the logger, or, if that is not possible, when it is one of the abstract bases of D578; record the choice as a decision. Tests first, in tests/conventions/loggers/: a base without `__init__` whose subclass in another package takes the logger is no breach; a class that logs with no `__init__` and no such subclass still is. Do not change tests/conventions/entities.  Follow AGENT.md and AGENT.md 'Harness code' where it applies; touch only the files of this task, and report any other file in blocked_by. Interface: LoggerArgumentScanner keeps its name, module and public method breaches(); the bases BaseService and BaseRepository of erp_entities, which D578 keeps without an __init__, are no breach.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests of the D577 rule: no Any and no object in a type annotation",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/typing/test_annotation_scanner.py",
      "tests/conventions/typing/test_annotations.py"
    ],
    "brief": "Write the tests of the fourth new rule of tests/conventions/ (acceptance criterion 11 of docs/tickets/T1.44/TICKET.md), from D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): Any and object are never written in a type annotation of any Python file of the repository, the harness's included, except in the signatures Python or a third-party base forces, listed by name in tests/conventions/helpers.py. (1) tests/conventions/typing/test_annotation_scanner.py: one TestAnnotationScanner class with fixture trees in tmp_path. Parametrise the breaches: a parameter `x: Any`, a return `-> object`, `Dict[str, object]`, `List[Any]`, `typing.Any`, a `ClassVar[object]`, an annotated variable, an attribute `self.x: object`, a string annotation \"Optional[object]\", each in a package src, in a package tests folder, in the repository's tests/ and in a harness file (.claude/scripts/erp_harness/..., .github/scripts/erp_ci/...). Cases that must pass: `class X(object)`, `SENTINEL = object()`, `isinstance(v, object)`, and `def __eq__(self, other: object) -> bool` when the scanner is built with forced=frozenset({\"__eq__\"}). The same function is reported when the scanner is built with forced=frozenset(). Do not depend on the content of FORCED_ANNOTATIONS. (2) tests/conventions/typing/test_annotations.py: a TestAnnotations class asserting AnnotationScanner(ROOT).any_or_object_annotations() == []. The folder tests/conventions/typing/ then holds five Python files, its limit: add no other. Follow AGENT.md, Tests. Your own files hold no Any or object annotation and no | union. Write to the interface of this task.\n\nInterface (the tests and the code meet on it): Module tests/conventions/typing/annotation_scanner.py (no base class):\n\nclass AnnotationScanner:\n    BANNED: ClassVar[FrozenSet[str]] = frozenset({\"Any\", \"object\"})\n    def __init__(self, root: Path, forced: Optional[FrozenSet[str]] = None) -> None   # forced defaults to tests.conventions.helpers.FORCED_ANNOTATIONS\n    def any_or_object_annotations(self) -> List[str]\n\n- Reports every annotation that names Any or object: bare, dotted (typing.Any, builtins.object), inside a subscript (Dict[str, object]) or inside a string annotation (parsed), on a parameter, a return, or an annotated assignment (module, class, ClassVar, instance attribute, local variable).\n- Reads every .py file of the src and tests folders of every package (tests.conventions.helpers.package_folders(root)), of the repository's tests/ (root / \"tests\"), and every harness file (tests.conventions.harness.harness_files.HarnessFiles(root).all_files()); folders of tests.conventions.helpers.SKIPPED_FOLDERS left out.\n- A function whose name is in `forced` may name Any or object in its parameters and return.\n- Base classes (`class X(object)`) and values (`object()`, `isinstance(v, object)`) are never reported.\n- Returns one text per offender, \"<path relative to root>:<line> <annotation text>\", sorted; [] when clean. Nothing is raised.\n\ntests.conventions.helpers.FORCED_ANNOTATIONS: FrozenSet[str], the names of the functions whose signature Python or a third-party base class forces to name Any or object (for example \"__eq__\"), one per line with a comment naming who forces it.\n\nModule tests/conventions/typing/test_annotations.py: class TestAnnotations asserting AnnotationScanner(ROOT).any_or_object_annotations() == [].",
    "done_when": "`uv run ruff check tests/conventions/typing` passes; `uv run pytest tests/conventions/typing/test_annotation_scanner.py tests/conventions/typing/test_annotations.py -n 2` fails only because tests.conventions.typing.annotation_scanner does not exist yet.",
    "interface": "Module tests/conventions/typing/annotation_scanner.py (no base class):\n\nclass AnnotationScanner:\n    BANNED: ClassVar[FrozenSet[str]] = frozenset({\"Any\", \"object\"})\n    def __init__(self, root: Path, forced: Optional[FrozenSet[str]] = None) -> None   # forced defaults to tests.conventions.helpers.FORCED_ANNOTATIONS\n    def any_or_object_annotations(self) -> List[str]\n\n- Reports every annotation that names Any or object: bare, dotted (typing.Any, builtins.object), inside a subscript (Dict[str, object]) or inside a string annotation (parsed), on a parameter, a return, or an annotated assignment (module, class, ClassVar, instance attribute, local variable).\n- Reads every .py file of the src and tests folders of every package (tests.conventions.helpers.package_folders(root)), of the repository's tests/ (root / \"tests\"), and every harness file (tests.conventions.harness.harness_files.HarnessFiles(root).all_files()); folders of tests.conventions.helpers.SKIPPED_FOLDERS left out.\n- A function whose name is in `forced` may name Any or object in its parameters and return.\n- Base classes (`class X(object)`) and values (`object()`, `isinstance(v, object)`) are never reported.\n- Returns one text per offender, \"<path relative to root>:<line> <annotation text>\", sorted; [] when clean. Nothing is raised.\n\ntests.conventions.helpers.FORCED_ANNOTATIONS: FrozenSet[str], the names of the functions whose signature Python or a third-party base class forces to name Any or object (for example \"__eq__\"), one per line with a comment naming who forces it.\n\nModule tests/conventions/typing/test_annotations.py: class TestAnnotations asserting AnnotationScanner(ROOT).any_or_object_annotations() == [].",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests of CI without the old layout",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/ci/bruno_collection/helpers.py",
      "tests/ci/check_contract/test_check_contract.py",
      "tests/ci/detect_changes/helpers.py",
      "tests/ci/detect_changes/image_names/test_image_names.py",
      "tests/ci/detect_changes/new_layout/test_new_layout.py",
      "tests/ci/detect_changes/repository_layout/helpers.py",
      "tests/ci/detect_changes/repository_layout/test_layout_follows_the_files.py",
      "tests/ci/detect_changes/test_detect_changes.py",
      "tests/ci/feature_study/study_note/helpers.py",
      "tests/ci/gitignore/test_logs_folders.py",
      "tests/ci/models/helpers.py",
      "tests/ci/release/test_automerge.py",
      "tests/ci/specs_feature/helpers.py",
      "tests/ci/specs_feature/test_specs_feature.py",
      "tests/ci/check_contract/conftest.py"
    ],
    "brief": "The CI no longer reads the old layout (acceptance criterion 2 of docs/tickets/T1.44/TICKET.md). D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consequences') says the harness, the CI and the start rule read both layouts until T1.44 removes the support of the old one. In the listed tests of tests/ci/, turn every fixture that builds a service at `backend/services/<service>` (now `backend/<service>`, holding its Dockerfile) into the D576 layout, and drop the cases that prove both layouts are read. In tests/ci/detect_changes/new_layout/test_new_layout.py, add cases proving that a change under the old services folder of `backend/services/x` (now `backend/x`) selects no service, and that the bruno collection command refuses or ignores a service folder of the old layout. A mention in text that is no fixture may stay if the same line states the move. The lines you change hold no Any or object annotation (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md) and no | union. Write to the interface of this task.\n\nInterface (the tests and the code meet on it): .github/scripts/erp_ci/changes/change_discovery.py: its class keeps every public method and signature; it reads only the D576 layout: a service is a folder backend/<name>/ holding a Dockerfile (or the manifest the method reads), models and shared and hidden or _ folders left out; the SERVICES ClassVar (the D438 folder of `backend/services/<service>`, now `backend/<service>`) is removed.\n.github/scripts/erp_ci/changes/models/change_selection.py, .github/scripts/erp_ci/changes/commands/detect_changes_command.py: same fields and usage, services named backend/<name> only.\n.github/scripts/erp_ci/api/bruno_renderer.py and .github/scripts/erp_ci/api/commands/bruno_collection_command.py: --service backend/<name> only; usage text names backend/<name>.\n\nAlso own tests/ci/check_contract/conftest.py (plan change approved by the person, 2026-12-02): its repo fixture writes the openapi.json at backend/services/platform/openapi.json (line 23). Point it at backend/platform/openapi.json, the path test_check_contract.py now uses, and change nothing else in it.",
    "done_when": "`uv run ruff check tests/ci` passes; `uv run pytest tests/ci/detect_changes tests/ci/bruno_collection -n 2` fails only on the cases of the old layout that erp_ci still reads.",
    "interface": ".github/scripts/erp_ci/changes/change_discovery.py: its class keeps every public method and signature; it reads only the D576 layout: a service is a folder backend/<name>/ holding a Dockerfile (or the manifest the method reads), models and shared and hidden or _ folders left out; the SERVICES ClassVar (the D438 folder of `backend/services/<service>`, now `backend/<service>`) is removed.\n.github/scripts/erp_ci/changes/models/change_selection.py, .github/scripts/erp_ci/changes/commands/detect_changes_command.py: same fields and usage, services named backend/<name> only.\n.github/scripts/erp_ci/api/bruno_renderer.py and .github/scripts/erp_ci/api/commands/bruno_collection_command.py: --service backend/<name> only; usage text names backend/<name>.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests of the Google-sections docstring rule of D576",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/docstrings/test_docstring_section_scanner.py",
      "tests/conventions/docstrings/test_docstring_sections.py"
    ],
    "brief": "Write the tests of the third new rule of tests/conventions/ (acceptance criterion 10 of docs/tickets/T1.44/TICKET.md), from D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'). In every docstring of backend/, plugins/, sdk/ and the harness (.claude/, .github/scripts/), tests left out, the summary line is followed only by Google sections (Attributes:, Args:, Returns:, Yields:, Raises:, Notes:), and every other detail sits under Notes:. (1) tests/conventions/docstrings/test_docstring_section_scanner.py: one TestDocstringSectionScanner class with fixture trees in tmp_path. Use a package under backend/shared/<lib>/src/<pkg>/ or a service backend/<service>/ with its Dockerfile and pyproject.toml, and harness files under .claude/scripts/erp_harness/ and .github/scripts/erp_ci/ with a root pyproject.toml, as tests/conventions/harness/test_harness_scanner.py writes it. Breaches that must be reported: a paragraph of prose after the summary at the docstring's own indentation, a 'Usage:' or 'Example:' header, and a summary wrapped onto a second line. Cases that must pass: a summary alone; a summary then sections with indented bodies; a module, class, function, method and nested-function docstring; an endpoint docstring (a line \\f) whose lines before \\f are its OpenAPI description; the same breach in a tests/ folder of a package or in the repository's tests/. (2) tests/conventions/docstrings/test_docstring_sections.py: a TestDocstringSections class asserting DocstringSectionScanner(ROOT).prose_outside_sections() == []. Follow AGENT.md, Tests. No Any or object in an annotation (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md) and no | union. Write to the interface of this task.\n\nInterface (the tests and the code meet on it): Module tests/conventions/docstrings/docstring_section_scanner.py (no base class):\n\nclass DocstringSectionScanner:\n    GOOGLE_SECTIONS: ClassVar[Tuple[str, ...]] = (\"Attributes:\", \"Args:\", \"Returns:\", \"Yields:\", \"Raises:\", \"Notes:\")\n    FORM_FEED: ClassVar[str] = \"\\f\"\n    def __init__(self, root: Path) -> None\n    def prose_outside_sections(self) -> List[str]\n\n- Reads every module, class, function and method docstring (nested ones included) of the src folders of every package (tests.conventions.helpers.source_folders(root)) and of every harness file (tests.conventions.harness.harness_files.HarnessFiles(root).all_files()); every tests folder is left out.\n- The first line is the summary. After it, every non-blank line at the docstring's own indentation must be one of GOOGLE_SECTIONS; lines indented under a header belong to it.\n- In a docstring holding a line equal to FORM_FEED once stripped (an endpoint's), the lines before that line are its OpenAPI description and are allowed.\n- Returns one text per offending docstring, \"<path relative to root>:<line> <name>: <first offending line, stripped, cut to 60 characters>\", sorted; [] when clean. Nothing is raised.\n\nModule tests/conventions/docstrings/test_docstring_sections.py: class TestDocstringSections asserting DocstringSectionScanner(ROOT).prose_outside_sections() == [].",
    "done_when": "`uv run ruff check tests/conventions/docstrings` passes; `uv run pytest tests/conventions/docstrings -n 2` fails only because tests.conventions.docstrings.docstring_section_scanner does not exist yet.",
    "interface": "Module tests/conventions/docstrings/docstring_section_scanner.py (no base class):\n\nclass DocstringSectionScanner:\n    GOOGLE_SECTIONS: ClassVar[Tuple[str, ...]] = (\"Attributes:\", \"Args:\", \"Returns:\", \"Yields:\", \"Raises:\", \"Notes:\")\n    FORM_FEED: ClassVar[str] = \"\\f\"\n    def __init__(self, root: Path) -> None\n    def prose_outside_sections(self) -> List[str]\n\n- Reads every module, class, function and method docstring (nested ones included) of the src folders of every package (tests.conventions.helpers.source_folders(root)) and of every harness file (tests.conventions.harness.harness_files.HarnessFiles(root).all_files()); every tests folder is left out.\n- The first line is the summary. After it, every non-blank line at the docstring's own indentation must be one of GOOGLE_SECTIONS; lines indented under a header belong to it.\n- In a docstring holding a line equal to FORM_FEED once stripped (an endpoint's), the lines before that line are its OpenAPI description and are allowed.\n- Returns one text per offending docstring, \"<path relative to root>:<line> <name>: <first offending line, stripped, cut to 60 characters>\", sorted; [] when clean. Nothing is raised.\n\nModule tests/conventions/docstrings/test_docstring_sections.py: class TestDocstringSections asserting DocstringSectionScanner(ROOT).prose_outside_sections() == [].",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests of the endpoint rules of D576 (async endpoints, the \\f docstring)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/endpoints/test_endpoint_scanner.py",
      "tests/conventions/endpoints/test_endpoints.py"
    ],
    "brief": "Write the tests of the first two new rules of tests/conventions/ (acceptance criteria 8 and 9 of docs/tickets/T1.44/TICKET.md), from D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'). Every endpoint of a service's api/ layer is an async def. Every endpoint's docstring is its OpenAPI description, then a line \\f, then its Google sections. No other docstring holds \\f. (1) tests/conventions/endpoints/test_endpoint_scanner.py: one TestEndpointScanner class that builds fixture trees in tmp_path. A fixture service is backend/<service>/ with a Dockerfile, a pyproject.toml with [project] name and src/erp_<service>/api/v1/<router>.py. Add a root pyproject.toml when a fixture holds harness files, as tests/conventions/harness/test_harness_scanner.py does. Cover each breach failing and each clean case passing. sync_endpoints reports a sync `def` endpoint decorated with @router.get, and not an async one. endpoint_docstrings_without_form_feed reports an endpoint docstring with no \\f line, with prose after the \\f line other than Google sections, or with no description before it. form_feeds_outside_endpoints reports a \\f in a class, function or module docstring of a src folder or of a harness file (.claude/scripts/erp_harness/...), and not one in a tests/ file. A provider of api/dependencies.py, with no route decorator, is no endpoint. (2) tests/conventions/endpoints/test_endpoints.py: a TestEndpoints class, parametrised over the three rule names, that asserts EndpointScanner(ROOT).<rule>() == [] on the repository. Follow AGENT.md, Tests: one class a file, tests named as sentences, no Any or object in any annotation (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md), no union written with |. Write to the interface of this task.\n\nInterface (the tests and the code meet on it): Module tests/conventions/endpoints/endpoint_scanner.py (no base class):\n\nclass EndpointScanner:\n    ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"get\", \"post\", \"put\", \"patch\", \"delete\", \"head\", \"options\", \"api_route\", \"websocket\"})\n    FORM_FEED: ClassVar[str] = \"\\f\"\n    GOOGLE_SECTIONS: ClassVar[Tuple[str, ...]] = (\"Attributes:\", \"Args:\", \"Returns:\", \"Yields:\", \"Raises:\", \"Notes:\")\n    def __init__(self, root: Path) -> None\n    def sync_endpoints(self) -> List[str]\n    def endpoint_docstrings_without_form_feed(self) -> List[str]\n    def form_feeds_outside_endpoints(self) -> List[str]\n\n- An endpoint is a module-level function of a file under <service>/src/<pkg>/api/ of a service found by tests.conventions.helpers.service_folders(root) (a folder backend/<name>/ holding a Dockerfile), decorated with @<name>.<one of ROUTE_METHODS>(...).\n- sync_endpoints: each endpoint written `def`, not `async def`.\n- endpoint_docstrings_without_form_feed: each endpoint with no docstring, or whose docstring has no line equal to FORM_FEED once stripped, or no non-blank line before it, or, after it, a non-blank line at the docstring's own indentation that is not one of GOOGLE_SECTIONS (lines indented under a header belong to it).\n- form_feeds_outside_endpoints: each module, class, function or method docstring holding FORM_FEED that is not an endpoint's, in the src folders of every package (tests.conventions.helpers.source_folders(root)) and in every harness file (tests.conventions.harness.harness_files.HarnessFiles(root).all_files()); tests folders left out.\n- Each method returns one text per offender, \"<path relative to root>:<line> <reason>\", sorted; [] when clean. Nothing is raised.\n\nModule tests/conventions/endpoints/test_endpoints.py: class TestEndpoints, parametrised over the three method names, asserting EndpointScanner(ROOT).<rule>() == [] (ROOT from tests.conventions.helpers).",
    "done_when": "`uv run ruff check tests/conventions/endpoints` passes; `uv run pytest tests/conventions/endpoints -n 2` fails only because tests.conventions.endpoints.endpoint_scanner does not exist yet.",
    "interface": "Module tests/conventions/endpoints/endpoint_scanner.py (no base class):\n\nclass EndpointScanner:\n    ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"get\", \"post\", \"put\", \"patch\", \"delete\", \"head\", \"options\", \"api_route\", \"websocket\"})\n    FORM_FEED: ClassVar[str] = \"\\f\"\n    GOOGLE_SECTIONS: ClassVar[Tuple[str, ...]] = (\"Attributes:\", \"Args:\", \"Returns:\", \"Yields:\", \"Raises:\", \"Notes:\")\n    def __init__(self, root: Path) -> None\n    def sync_endpoints(self) -> List[str]\n    def endpoint_docstrings_without_form_feed(self) -> List[str]\n    def form_feeds_outside_endpoints(self) -> List[str]\n\n- An endpoint is a module-level function of a file under <service>/src/<pkg>/api/ of a service found by tests.conventions.helpers.service_folders(root) (a folder backend/<name>/ holding a Dockerfile), decorated with @<name>.<one of ROUTE_METHODS>(...).\n- sync_endpoints: each endpoint written `def`, not `async def`.\n- endpoint_docstrings_without_form_feed: each endpoint with no docstring, or whose docstring has no line equal to FORM_FEED once stripped, or no non-blank line before it, or, after it, a non-blank line at the docstring's own indentation that is not one of GOOGLE_SECTIONS (lines indented under a header belong to it).\n- form_feeds_outside_endpoints: each module, class, function or method docstring holding FORM_FEED that is not an endpoint's, in the src folders of every package (tests.conventions.helpers.source_folders(root)) and in every harness file (tests.conventions.harness.harness_files.HarnessFiles(root).all_files()); tests folders left out.\n- Each method returns one text per offender, \"<path relative to root>:<line> <reason>\", sorted; [] when clean. Nothing is raised.\n\nModule tests/conventions/endpoints/test_endpoints.py: class TestEndpoints, parametrised over the three method names, asserting EndpointScanner(ROOT).<rule>() == [] (ROOT from tests.conventions.helpers).",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Tests of the D578 operation traits (async, get against read, _unsupported and its body)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/entities/operations/test_entity_operation_scanner.py",
      "tests/conventions/entities/operations/test_entity_operations.py"
    ],
    "brief": "Write the tests of the fifth, sixth and seventh new rules of tests/conventions/ (acceptance criteria 12, 13 and 14 of docs/tickets/T1.44/TICKET.md), from D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md, 'Choice'). The five operations are async. A service has get and a repository has read. The `_unsupported(operation)` helper logs and returns the SEOperationNotSupportedError, and an unsupported operation's body is `raise self._unsupported(\"<operation>\")`. The layout is D576's (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), with the file names of D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md): service/<entity>/<entity>.py holds <Entity>Service and storage/<entity>/<entity>.py holds <Entity>Repository. Write the fixtures with these names, and add one fixture proving that a service class is found by its name and its layer folder whatever its file is called. (1) tests/conventions/entities/operations/test_entity_operation_scanner.py: one TestEntityOperationScanner class. Its fixture services in tmp_path are backend/<service>/Dockerfile, a pyproject.toml with [project] name, src/erp_<service>/service/<entity>/<entity>.py and storage/<entity>/<entity>.py. Its fixture bases are a BaseService or BaseRepository class in backend/shared/<lib>/src/<pkg>/ or in a service's entities/ folder. Cover each breach and its clean twin: a sync `def create` in a service, a sync `def read` in a repository, a sync operation in a base; a service with `read`, a repository with `get`; an `_unsupported` that raises, or returns nothing; an operation that raises SEOperationNotSupportedError directly, one that calls self._unsupported without raise, one with another statement beside the raise, one whose argument is not its own name, and a call of `self._not_supported(...)`. A docstring before the raise is allowed. (2) tests/conventions/entities/operations/test_entity_operations.py: a TestEntityOperations class, parametrised over the four rule names, asserting EntityOperationScanner(ROOT).<rule>() == []. No Any or object in an annotation (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md). Write to the interface of this task.\n\nInterface (the tests and the code meet on it): Module tests/conventions/entities/operations/entity_operation_scanner.py (no base class):\n\nclass EntityOperationScanner:\n    SERVICE_OPERATIONS: ClassVar[Tuple[str, ...]] = (\"create\", \"get\", \"update\", \"delete\", \"list\")\n    REPOSITORY_OPERATIONS: ClassVar[Tuple[str, ...]] = (\"create\", \"read\", \"update\", \"delete\", \"list\")\n    UNSUPPORTED_HELPER: ClassVar[str] = \"_unsupported\"\n    RAISING_HELPER: ClassVar[str] = \"_not_supported\"\n    UNSUPPORTED_ERROR: ClassVar[str] = \"SEOperationNotSupportedError\"\n    def __init__(self, root: Path) -> None\n    def sync_operations(self) -> List[str]\n    def misnamed_reads(self) -> List[str]\n    def raising_unsupported_helpers(self) -> List[str]\n    def unsupported_bodies(self) -> List[str]\n\n- Service classes: every module-level class whose name ends in `Service` in a module under src/<pkg>/service/ of every service found by tests.conventions.helpers.service_folders(root) (D579 names the file after its entity: service/<entity>/<entity>.py), and every class named BaseService in a src folder of tests.conventions.helpers.source_folders(root). Repository classes: every module-level class whose name ends in `Repository` in a module under src/<pkg>/storage/ of those services, and every class named BaseRepository. File names are never used to find them.\n- sync_operations: an operation of SERVICE_OPERATIONS in a service class, or of REPOSITORY_OPERATIONS in a repository class, written `def`.\n- misnamed_reads: a service class with a method `read`, a repository class with a method `get`.\n- raising_unsupported_helpers: a method named UNSUPPORTED_HELPER, in any class of any src folder, that holds a `raise` or has no `return <value>`.\n- unsupported_bodies: an operation that raises UNSUPPORTED_ERROR or calls self._unsupported and whose body is not exactly an optional docstring then `raise self._unsupported(\"<its own name>\")`; and every call of a method named RAISING_HELPER.\n- Each method returns one text per offender, \"<path relative to root>:<line> <reason>\", sorted; [] when clean. Nothing is raised.\n\nModule tests/conventions/entities/operations/test_entity_operations.py: class TestEntityOperations, parametrised over the four method names, asserting EntityOperationScanner(ROOT).<rule>() == [].",
    "done_when": "`uv run ruff check tests/conventions/entities/operations` passes; `uv run pytest tests/conventions/entities/operations -n 2` fails only because tests.conventions.entities.operations.entity_operation_scanner does not exist yet.",
    "interface": "Module tests/conventions/entities/operations/entity_operation_scanner.py (no base class):\n\nclass EntityOperationScanner:\n    SERVICE_OPERATIONS: ClassVar[Tuple[str, ...]] = (\"create\", \"get\", \"update\", \"delete\", \"list\")\n    REPOSITORY_OPERATIONS: ClassVar[Tuple[str, ...]] = (\"create\", \"read\", \"update\", \"delete\", \"list\")\n    UNSUPPORTED_HELPER: ClassVar[str] = \"_unsupported\"\n    RAISING_HELPER: ClassVar[str] = \"_not_supported\"\n    UNSUPPORTED_ERROR: ClassVar[str] = \"SEOperationNotSupportedError\"\n    def __init__(self, root: Path) -> None\n    def sync_operations(self) -> List[str]\n    def misnamed_reads(self) -> List[str]\n    def raising_unsupported_helpers(self) -> List[str]\n    def unsupported_bodies(self) -> List[str]\n\n- Service classes: every module-level class whose name ends in `Service` in a module under src/<pkg>/service/ of every service found by tests.conventions.helpers.service_folders(root) (D579 names the file after its entity: service/<entity>/<entity>.py), and every class named BaseService in a src folder of tests.conventions.helpers.source_folders(root). Repository classes: every module-level class whose name ends in `Repository` in a module under src/<pkg>/storage/ of those services, and every class named BaseRepository. File names are never used to find them.\n- sync_operations: an operation of SERVICE_OPERATIONS in a service class, or of REPOSITORY_OPERATIONS in a repository class, written `def`.\n- misnamed_reads: a service class with a method `read`, a repository class with a method `get`.\n- raising_unsupported_helpers: a method named UNSUPPORTED_HELPER, in any class of any src folder, that holds a `raise` or has no `return <value>`.\n- unsupported_bodies: an operation that raises UNSUPPORTED_ERROR or calls self._unsupported and whose body is not exactly an optional docstring then `raise self._unsupported(\"<its own name>\")`; and every call of a method named RAISING_HELPER.\n- Each method returns one text per offender, \"<path relative to root>:<line> <reason>\", sorted; [] when clean. Nothing is raised.\n\nModule tests/conventions/entities/operations/test_entity_operations.py: class TestEntityOperations, parametrised over the four method names, asserting EntityOperationScanner(ROOT).<rule>() == [].",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Tests of the D578 wiring traits (logger, injected repositories, Notes, unsupported tests)",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/entities/wiring/test_entity_wiring_scanner.py",
      "tests/conventions/entities/wiring/test_entity_wiring.py"
    ],
    "brief": "Write the tests of the eighth to eleventh new rules of tests/conventions/ (acceptance criteria 15 to 18 of docs/tickets/T1.44/TICKET.md), from D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md, 'Choice' and 'Consequences'):\n- Every service and repository defines its __init__, whose last parameter is `logger: Optional[Logger] = None`, and a base has no __init__.\n- Each repository a service uses is an Optional[<X>Repository] = None constructor parameter, built by default inside it, in an attribute named after the entity and never `repository`.\n- The class's Notes: lists its unsupported operations and, for a service, its commands beyond the five.\n- Each class with an unsupported operation has a parametrised test_unsupported_operations.py with pytest.raises(SEOperationNotSupportedError).\nThe file names are those of D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md): service/<entity>/<entity>.py and storage/<entity>/<entity>.py. (1) tests/conventions/entities/wiring/test_entity_wiring_scanner.py: one TestEntityWiringScanner class. Its fixture services in tmp_path are backend/<service>/Dockerfile, pyproject.toml, src/erp_<service>/service/<entity>/<entity>.py, storage/<entity>/<entity>.py, tests/service/<entity>/... and tests/storage/<entity>/.... Cover each breach and its clean twin: no __init__; logger not last; logger without its default or annotation; a base with __init__; a service that builds `RequestRepository(...)` with no parameter to give it, or outside the `self.x = x if x else XRepository(...)` fallback; an attribute named repository; a Notes: missing an unsupported operation or a command (names written ``name``); an unsupported operation with no test_unsupported_operations.py, or one without pytest.mark.parametrize. A class that supports all five operations needs no such file. (2) tests/conventions/entities/wiring/test_entity_wiring.py: a TestEntityWiring class, parametrised over the four rule names, asserting EntityWiringScanner(ROOT).<rule>() == []. No Any or object in an annotation (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md). Write to the interface of this task.\n\nInterface (the tests and the code meet on it): Module tests/conventions/entities/wiring/entity_wiring_scanner.py (no base class):\n\nclass EntityWiringScanner:\n    SERVICE_OPERATIONS: ClassVar[Tuple[str, ...]] = (\"create\", \"get\", \"update\", \"delete\", \"list\")\n    REPOSITORY_OPERATIONS: ClassVar[Tuple[str, ...]] = (\"create\", \"read\", \"update\", \"delete\", \"list\")\n    LOGGER_PARAMETER: ClassVar[str] = \"logger\"\n    LOGGER_ANNOTATION: ClassVar[str] = \"Optional[Logger]\"\n    FORBIDDEN_ATTRIBUTE: ClassVar[str] = \"repository\"\n    REPOSITORY_SUFFIX: ClassVar[str] = \"Repository\"\n    UNSUPPORTED_TESTS: ClassVar[str] = \"test_unsupported_operations.py\"\n    def __init__(self, root: Path) -> None\n    def constructors_without_logger(self) -> List[str]\n    def repositories_not_injected(self) -> List[str]\n    def notes_missing_operations(self) -> List[str]\n    def missing_unsupported_tests(self) -> List[str]\n\n- Entity classes: every module-level class whose name ends in `Service` in a module under src/<pkg>/service/, and every module-level class whose name ends in `Repository` in a module under src/<pkg>/storage/, of every service found by tests.conventions.helpers.service_folders(root) (D579 files: service/<entity>/<entity>.py, storage/<entity>/<entity>.py). File names are never used to find them.\n- constructors_without_logger: an entity class without its own __init__, or whose last parameter is not `logger` annotated Optional[Logger] with default None; and every class named BaseService or BaseRepository in a src folder (tests.conventions.helpers.source_folders(root)) that defines __init__.\n- repositories_not_injected: in a service class, an attribute named FORBIDDEN_ATTRIBUTE; and a call of a name ending in REPOSITORY_SUFFIX that is not the fallback of `self.<attr> = <param> if <param> else <X>Repository(...)` in __init__, where <param> is a parameter annotated Optional[<X>Repository] with default None.\n- notes_missing_operations: an entity class whose docstring's Notes: section does not name, as ``<name>``, each of its unsupported operations (an operation whose body is `raise self._unsupported(...)`) and, for a service, each public method beyond SERVICE_OPERATIONS.\n- missing_unsupported_tests: an entity class with at least one unsupported operation and no UNSUPPORTED_TESTS file, under <service>/tests/ in the folder that mirrors the class's module folder (tests/service/<entity>/ for service/<entity>/<entity>.py, tests/storage/<entity>/ for storage/<entity>/<entity>.py) or one of its sub-folders, that holds both `pytest.mark.parametrize` and `SEOperationNotSupportedError`.\n- Each method returns one text per offender, \"<path relative to root>:<line> <reason>\", sorted; [] when clean. Nothing is raised.\n\nModule tests/conventions/entities/wiring/test_entity_wiring.py: class TestEntityWiring, parametrised over the four method names, asserting EntityWiringScanner(ROOT).<rule>() == [].",
    "done_when": "`uv run ruff check tests/conventions/entities/wiring` passes; `uv run pytest tests/conventions/entities/wiring -n 2` fails only because tests.conventions.entities.wiring.entity_wiring_scanner does not exist yet.",
    "interface": "Module tests/conventions/entities/wiring/entity_wiring_scanner.py (no base class):\n\nclass EntityWiringScanner:\n    SERVICE_OPERATIONS: ClassVar[Tuple[str, ...]] = (\"create\", \"get\", \"update\", \"delete\", \"list\")\n    REPOSITORY_OPERATIONS: ClassVar[Tuple[str, ...]] = (\"create\", \"read\", \"update\", \"delete\", \"list\")\n    LOGGER_PARAMETER: ClassVar[str] = \"logger\"\n    LOGGER_ANNOTATION: ClassVar[str] = \"Optional[Logger]\"\n    FORBIDDEN_ATTRIBUTE: ClassVar[str] = \"repository\"\n    REPOSITORY_SUFFIX: ClassVar[str] = \"Repository\"\n    UNSUPPORTED_TESTS: ClassVar[str] = \"test_unsupported_operations.py\"\n    def __init__(self, root: Path) -> None\n    def constructors_without_logger(self) -> List[str]\n    def repositories_not_injected(self) -> List[str]\n    def notes_missing_operations(self) -> List[str]\n    def missing_unsupported_tests(self) -> List[str]\n\n- Entity classes: every module-level class whose name ends in `Service` in a module under src/<pkg>/service/, and every module-level class whose name ends in `Repository` in a module under src/<pkg>/storage/, of every service found by tests.conventions.helpers.service_folders(root) (D579 files: service/<entity>/<entity>.py, storage/<entity>/<entity>.py). File names are never used to find them.\n- constructors_without_logger: an entity class without its own __init__, or whose last parameter is not `logger` annotated Optional[Logger] with default None; and every class named BaseService or BaseRepository in a src folder (tests.conventions.helpers.source_folders(root)) that defines __init__.\n- repositories_not_injected: in a service class, an attribute named FORBIDDEN_ATTRIBUTE; and a call of a name ending in REPOSITORY_SUFFIX that is not the fallback of `self.<attr> = <param> if <param> else <X>Repository(...)` in __init__, where <param> is a parameter annotated Optional[<X>Repository] with default None.\n- notes_missing_operations: an entity class whose docstring's Notes: section does not name, as ``<name>``, each of its unsupported operations (an operation whose body is `raise self._unsupported(...)`) and, for a service, each public method beyond SERVICE_OPERATIONS.\n- missing_unsupported_tests: an entity class with at least one unsupported operation and no UNSUPPORTED_TESTS file, under <service>/tests/ in the folder that mirrors the class's module folder (tests/service/<entity>/ for service/<entity>/<entity>.py, tests/storage/<entity>/ for storage/<entity>/<entity>.py) or one of its sub-folders, that holds both `pytest.mark.parametrize` and `SEOperationNotSupportedError`.\n- Each method returns one text per offender, \"<path relative to root>:<line> <reason>\", sorted; [] when clean. Nothing is raised.\n\nModule tests/conventions/entities/wiring/test_entity_wiring.py: class TestEntityWiring, parametrised over the four method names, asserting EntityWiringScanner(ROOT).<rule>() == [].",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "Tests of the harness layout package without the old layout and the codemods",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/layout/test_backend_layout.py",
      "tests/harness/layout/test_derived_files.py",
      "tests/harness/layout/test_model_importer_areas.py",
      "tests/harness/layout/commands/test_move_services_command.py",
      "tests/harness/layout/moves/",
      "tests/harness/layout/shapes/"
    ],
    "brief": "The layout codemods and the support of the old layout leave the harness (acceptance criterion 2 of docs/tickets/T1.44/TICKET.md). The sources are D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consequences'), D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md: the codemods are removed after the renames), TKT-27, and the single target tree of docs/technical/architecture/repository-layout.md. Rewrite their tests first. Delete the tests of the removed codemods: tests/harness/layout/commands/test_move_services_command.py and every file of tests/harness/layout/moves/ (its modules/ sub-folder included) and of tests/harness/layout/shapes/. Removing a test removes no code: move_modules.py itself stays until K17 runs, after the renames. In tests/harness/layout/test_backend_layout.py, test_derived_files.py and test_model_importer_areas.py, drop every case of a service at `backend/services/<service>` (now `backend/<service>`). Add cases proving the old layout is no longer read: BackendLayout.service_folders() does not list a folder under the old services folder, is_service_folder of a three-part old path is False, service_of of a file under the old folder returns no old-layout folder, and package_folders() and distributions() find only the D576 services. Keep tests/harness/layout/paths/test_retired_lines.py as it is. No Any or object in an annotation (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md), no | union. Write to the interface of this task.\n\nInterface (the tests and the code meet on it): .claude/scripts/erp_harness/layout/backend_layout.py:\n\nclass BackendLayout:\n    BACKEND: ClassVar[str] = \"backend\"\n    LIBRARY_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"models\", \"shared\"})\n    SERVICE_MARKER: ClassVar[str] = \"Dockerfile\"\n    MANIFEST: ClassVar[str] = \"pyproject.toml\"\n    PACKAGE_GLOBS: ClassVar[Tuple[str, ...]] = (\"backend/models\", \"backend/shared/*\", \"plugins/*\", \"sdk\")\n    SERVICE_AREA: ClassVar[str] = r\"backend/(?!(?:models|shared)(?![\\w-]))[\\w-]+(?!\\.\\w)\"\n    def __init__(self, root: Path, logger: Optional[Logger] = None) -> None\n    def is_service_folder(self, folder: str) -> bool        # True only for backend/<name>, <name> visible, no dot, not a library folder\n    def service_of(self, path: str) -> Optional[str]         # backend/<name> or None\n    def service_folders(self) -> List[str]                   # backend/<name> holding a Dockerfile, sorted\n    def package_folders(self) -> List[str]\n    def package_of(self, path: str) -> Optional[str]\n    def distributions(self) -> Dict[str, str]\n- The SERVICES ClassVar (the D438 folder of `backend/services/<service>`, now `backend/<service>`) is removed.\n- Removed modules: erp_harness/layout/commands/move_services_command.py, erp_harness/layout/commands/move_modules_command.py, the packages erp_harness/layout/moves/ and erp_harness/layout/shapes/, erp_harness/layout/models/service_move_report.py, erp_harness/layout/models/module_move.py, the exceptions se_service_move_error.py and se_module_move_*.py of erp_harness/layout/models/exceptions/, and the command files .claude/scripts/layout/move_services.py, move_modules.py and shape_codemod.py.\n- Unchanged: erp_harness/layout/derived_files.py, model_importer_areas.py, ci_selection.py and paths/ keep their public classes and signatures.",
    "done_when": "`uv run ruff check tests/harness/layout` passes; `uv run pytest tests/harness/layout -n 2` fails only on the cases of the old layout BackendLayout still reads.",
    "interface": ".claude/scripts/erp_harness/layout/backend_layout.py:\n\nclass BackendLayout:\n    BACKEND: ClassVar[str] = \"backend\"\n    LIBRARY_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"models\", \"shared\"})\n    SERVICE_MARKER: ClassVar[str] = \"Dockerfile\"\n    MANIFEST: ClassVar[str] = \"pyproject.toml\"\n    PACKAGE_GLOBS: ClassVar[Tuple[str, ...]] = (\"backend/models\", \"backend/shared/*\", \"plugins/*\", \"sdk\")\n    SERVICE_AREA: ClassVar[str] = r\"backend/(?!(?:models|shared)(?![\\w-]))[\\w-]+(?!\\.\\w)\"\n    def __init__(self, root: Path, logger: Optional[Logger] = None) -> None\n    def is_service_folder(self, folder: str) -> bool        # True only for backend/<name>, <name> visible, no dot, not a library folder\n    def service_of(self, path: str) -> Optional[str]         # backend/<name> or None\n    def service_folders(self) -> List[str]                   # backend/<name> holding a Dockerfile, sorted\n    def package_folders(self) -> List[str]\n    def package_of(self, path: str) -> Optional[str]\n    def distributions(self) -> Dict[str, str]\n- The SERVICES ClassVar (the D438 folder of `backend/services/<service>`, now `backend/<service>`) is removed.\n- Removed modules: erp_harness/layout/commands/move_services_command.py, erp_harness/layout/commands/move_modules_command.py, the packages erp_harness/layout/moves/ and erp_harness/layout/shapes/, erp_harness/layout/models/service_move_report.py, erp_harness/layout/models/module_move.py, the exceptions se_service_move_error.py and se_module_move_*.py of erp_harness/layout/models/exceptions/, and the command files .claude/scripts/layout/move_services.py, move_modules.py and shape_codemod.py.\n- Unchanged: erp_harness/layout/derived_files.py, model_importer_areas.py, ci_selection.py and paths/ keep their public classes and signatures.",
    "wave": 1
  },
  {
    "id": "K08",
    "title": "Tests of harness checks and hooks without the old layout",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/check_plan/test_check_plan_screens.py",
      "tests/harness/check_ticket/test_check_ticket_front_end.py",
      "tests/harness/check_touched/runs/test_check_touched_open_tickets.py",
      "tests/harness/check_touched/test_check_touched_layout.py",
      "tests/harness/check_touched/test_check_touched_selection.py",
      "tests/harness/checks/failures/test_checks_environment.py",
      "tests/harness/checks/gaps/test_checks_image_failures.py",
      "tests/harness/checks/gaps/test_checks_readmes.py",
      "tests/harness/checks/gaps/test_checks_structure_across_tickets.py",
      "tests/harness/checks/gaps/test_checks_trivy.py",
      "tests/harness/checks/moves/test_checks_empty_folders.py",
      "tests/harness/checks/moves/test_checks_moved_files.py",
      "tests/harness/checks/origin/test_checks_origin_develop.py",
      "tests/harness/checks/pre_push/test_checks_e2e.py",
      "tests/harness/checks/runs/test_checks_front_end.py",
      "tests/harness/checks/runs/test_checks_harness_python.py",
      "tests/harness/checks/runs/test_checks_python.py",
      "tests/harness/checks/test_checks.py",
      "tests/harness/checks/test_checks_lfs.py",
      "tests/harness/checks/pre_push/helpers.py"
    ],
    "brief": "The harness no longer reads the old layout (acceptance criterion 2 of docs/tickets/T1.44/TICKET.md; D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consequences'; TKT-27). In the listed tests of check_plan, check_ticket, check_touched and checks, turn every fixture that builds a service at `backend/services/<service>` (now `backend/<service>`, with its Dockerfile) into the D576 layout, and drop the cases that prove both layouts are read. In tests/harness/check_touched/test_check_touched_layout.py, add a case proving that a file under the old services folder of `backend/services/x` (now `backend/x`) selects no service check. A test that states the T1.37 move itself (an empty-folder or moved-file check) keeps the move but writes the new path on the same line. A fixture file named after its layer (for example `customer_service.py`) follows D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md) and becomes `customer.py`. Do not touch tests/harness/layout/, which belongs to another task. The lines you change hold no Any or object annotation (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md). Write to the interface of this task.\n\nInterface (the tests and the code meet on it): .claude/scripts/erp_harness/layout/backend_layout.py:\n\nclass BackendLayout:\n    BACKEND: ClassVar[str] = \"backend\"\n    LIBRARY_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"models\", \"shared\"})\n    SERVICE_MARKER: ClassVar[str] = \"Dockerfile\"\n    MANIFEST: ClassVar[str] = \"pyproject.toml\"\n    PACKAGE_GLOBS: ClassVar[Tuple[str, ...]] = (\"backend/models\", \"backend/shared/*\", \"plugins/*\", \"sdk\")\n    SERVICE_AREA: ClassVar[str] = r\"backend/(?!(?:models|shared)(?![\\w-]))[\\w-]+(?!\\.\\w)\"\n    def __init__(self, root: Path, logger: Optional[Logger] = None) -> None\n    def is_service_folder(self, folder: str) -> bool        # True only for backend/<name>, <name> visible, no dot, not a library folder\n    def service_of(self, path: str) -> Optional[str]         # backend/<name> or None\n    def service_folders(self) -> List[str]                   # backend/<name> holding a Dockerfile, sorted\n    def package_folders(self) -> List[str]\n    def package_of(self, path: str) -> Optional[str]\n    def distributions(self) -> Dict[str, str]\n- The SERVICES ClassVar (the D438 folder of `backend/services/<service>`, now `backend/<service>`) is removed.\n- Removed modules: erp_harness/layout/commands/move_services_command.py, erp_harness/layout/commands/move_modules_command.py, the packages erp_harness/layout/moves/ and erp_harness/layout/shapes/, erp_harness/layout/models/service_move_report.py, erp_harness/layout/models/module_move.py, the exceptions se_service_move_error.py and se_module_move_*.py of erp_harness/layout/models/exceptions/, and the command files .claude/scripts/layout/move_services.py, move_modules.py and shape_codemod.py.\n- Unchanged: erp_harness/layout/derived_files.py, model_importer_areas.py, ci_selection.py and paths/ keep their public classes and signatures. Also own tests/harness/checks/pre_push/helpers.py: add \"models\" to PACKAGE_PARTS so the clean-tree fixtures copy erp_harness/models/, which ci_selection.py imports (json_types, D577). (plan change approved by the person, 2026-12-02)",
    "done_when": "`uv run ruff check tests/harness/check_plan tests/harness/check_ticket tests/harness/check_touched tests/harness/checks` passes; `uv run pytest tests/harness/check_touched -n 2` fails only on the cases of the old layout BackendLayout still reads.",
    "interface": ".claude/scripts/erp_harness/layout/backend_layout.py:\n\nclass BackendLayout:\n    BACKEND: ClassVar[str] = \"backend\"\n    LIBRARY_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"models\", \"shared\"})\n    SERVICE_MARKER: ClassVar[str] = \"Dockerfile\"\n    MANIFEST: ClassVar[str] = \"pyproject.toml\"\n    PACKAGE_GLOBS: ClassVar[Tuple[str, ...]] = (\"backend/models\", \"backend/shared/*\", \"plugins/*\", \"sdk\")\n    SERVICE_AREA: ClassVar[str] = r\"backend/(?!(?:models|shared)(?![\\w-]))[\\w-]+(?!\\.\\w)\"\n    def __init__(self, root: Path, logger: Optional[Logger] = None) -> None\n    def is_service_folder(self, folder: str) -> bool        # True only for backend/<name>, <name> visible, no dot, not a library folder\n    def service_of(self, path: str) -> Optional[str]         # backend/<name> or None\n    def service_folders(self) -> List[str]                   # backend/<name> holding a Dockerfile, sorted\n    def package_folders(self) -> List[str]\n    def package_of(self, path: str) -> Optional[str]\n    def distributions(self) -> Dict[str, str]\n- The SERVICES ClassVar (the D438 folder of `backend/services/<service>`, now `backend/<service>`) is removed.\n- Removed modules: erp_harness/layout/commands/move_services_command.py, erp_harness/layout/commands/move_modules_command.py, the packages erp_harness/layout/moves/ and erp_harness/layout/shapes/, erp_harness/layout/models/service_move_report.py, erp_harness/layout/models/module_move.py, the exceptions se_service_move_error.py and se_module_move_*.py of erp_harness/layout/models/exceptions/, and the command files .claude/scripts/layout/move_services.py, move_modules.py and shape_codemod.py.\n- Unchanged: erp_harness/layout/derived_files.py, model_importer_areas.py, ci_selection.py and paths/ keep their public classes and signatures.",
    "wave": 1
  },
  {
    "id": "K09",
    "title": "Tests of harness tickets, reports and team tools without the old layout",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/efficiency/helpers.py",
      "tests/harness/format_edited/test_format_edited.py",
      "tests/harness/guard_ownership/helpers.py",
      "tests/harness/planner_facts/test_planner_facts.py",
      "tests/harness/repair/cycles/helpers.py",
      "tests/harness/roadmap_gantt/helpers.py",
      "tests/harness/roadmap_gantt/test_roadmap_gantt_areas.py",
      "tests/harness/roadmap_gantt/test_roadmap_gantt_pilots.py",
      "tests/harness/signals/test_signals.py",
      "tests/harness/tickets/file_lock/helpers.py",
      "tests/harness/tickets/file_lock/test_tickets_file_lock_derived.py",
      "tests/harness/tickets/file_lock/test_tickets_file_lock_lock_files.py",
      "tests/harness/tickets/helpers.py",
      "tests/harness/tickets/test_tickets.py",
      "tests/harness/tickets/test_tickets_area_lock.py",
      "tests/harness/weakening/test_weakening.py",
      "tests/harness/wiring/test_agent_definitions.py",
      "tests/harness/wiring/test_ticket_workflows.py",
      "tests/harness/worker_handoff/helpers.py",
      "tests/harness/worker_record/test_worker_record.py",
      "tests/harness/workflows/gate_output/test_gate_output_size.py",
      "tests/layout/test_uv_workspace.py"
    ],
    "brief": "The harness and the start rule no longer read the old layout (acceptance criteria 2 and 6 of docs/tickets/T1.44/TICKET.md). D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consequences') says the harness, the CI and the start rule read both layouts until T1.44 removes the support of the old one. In the listed tests, turn every fixture that names a service at `backend/services/<service>` (now `backend/<service>`) into the D576 layout, and drop the cases that prove both layouts are read. In tests/harness/tickets/test_tickets_area_lock.py, add a case proving that an area written under the old services folder of `backend/services/x` (now `backend/x`) is no service area. In tests/harness/roadmap_gantt/test_roadmap_gantt_areas.py, add one proving that the area resolver gives no service for it. A fixture file named after its layer follows D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md). Do not touch tests/harness/layout/, which belongs to another task. The lines you change hold no Any or object annotation (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md). Write to the interface of this task.\n\nInterface (the tests and the code meet on it): .claude/scripts/erp_harness/layout/backend_layout.py:\n\nclass BackendLayout:\n    BACKEND: ClassVar[str] = \"backend\"\n    LIBRARY_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"models\", \"shared\"})\n    SERVICE_MARKER: ClassVar[str] = \"Dockerfile\"\n    MANIFEST: ClassVar[str] = \"pyproject.toml\"\n    PACKAGE_GLOBS: ClassVar[Tuple[str, ...]] = (\"backend/models\", \"backend/shared/*\", \"plugins/*\", \"sdk\")\n    SERVICE_AREA: ClassVar[str] = r\"backend/(?!(?:models|shared)(?![\\w-]))[\\w-]+(?!\\.\\w)\"\n    def __init__(self, root: Path, logger: Optional[Logger] = None) -> None\n    def is_service_folder(self, folder: str) -> bool        # True only for backend/<name>, <name> visible, no dot, not a library folder\n    def service_of(self, path: str) -> Optional[str]         # backend/<name> or None\n    def service_folders(self) -> List[str]                   # backend/<name> holding a Dockerfile, sorted\n    def package_folders(self) -> List[str]\n    def package_of(self, path: str) -> Optional[str]\n    def distributions(self) -> Dict[str, str]\n- The SERVICES ClassVar (the D438 folder of `backend/services/<service>`, now `backend/<service>`) is removed.\n- Removed modules: erp_harness/layout/commands/move_services_command.py, erp_harness/layout/commands/move_modules_command.py, the packages erp_harness/layout/moves/ and erp_harness/layout/shapes/, erp_harness/layout/models/service_move_report.py, erp_harness/layout/models/module_move.py, the exceptions se_service_move_error.py and se_module_move_*.py of erp_harness/layout/models/exceptions/, and the command files .claude/scripts/layout/move_services.py, move_modules.py and shape_codemod.py.\n- Unchanged: erp_harness/layout/derived_files.py, model_importer_areas.py, ci_selection.py and paths/ keep their public classes and signatures.",
    "done_when": "`uv run ruff check` passes on the listed files; `uv run pytest tests/harness/tickets/test_tickets_area_lock.py tests/harness/roadmap_gantt -n 2` fails only on the cases of the old layout BackendLayout still reads.",
    "interface": ".claude/scripts/erp_harness/layout/backend_layout.py:\n\nclass BackendLayout:\n    BACKEND: ClassVar[str] = \"backend\"\n    LIBRARY_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"models\", \"shared\"})\n    SERVICE_MARKER: ClassVar[str] = \"Dockerfile\"\n    MANIFEST: ClassVar[str] = \"pyproject.toml\"\n    PACKAGE_GLOBS: ClassVar[Tuple[str, ...]] = (\"backend/models\", \"backend/shared/*\", \"plugins/*\", \"sdk\")\n    SERVICE_AREA: ClassVar[str] = r\"backend/(?!(?:models|shared)(?![\\w-]))[\\w-]+(?!\\.\\w)\"\n    def __init__(self, root: Path, logger: Optional[Logger] = None) -> None\n    def is_service_folder(self, folder: str) -> bool        # True only for backend/<name>, <name> visible, no dot, not a library folder\n    def service_of(self, path: str) -> Optional[str]         # backend/<name> or None\n    def service_folders(self) -> List[str]                   # backend/<name> holding a Dockerfile, sorted\n    def package_folders(self) -> List[str]\n    def package_of(self, path: str) -> Optional[str]\n    def distributions(self) -> Dict[str, str]\n- The SERVICES ClassVar (the D438 folder of `backend/services/<service>`, now `backend/<service>`) is removed.\n- Removed modules: erp_harness/layout/commands/move_services_command.py, erp_harness/layout/commands/move_modules_command.py, the packages erp_harness/layout/moves/ and erp_harness/layout/shapes/, erp_harness/layout/models/service_move_report.py, erp_harness/layout/models/module_move.py, the exceptions se_service_move_error.py and se_module_move_*.py of erp_harness/layout/models/exceptions/, and the command files .claude/scripts/layout/move_services.py, move_modules.py and shape_codemod.py.\n- Unchanged: erp_harness/layout/derived_files.py, model_importer_areas.py, ci_selection.py and paths/ keep their public classes and signatures.",
    "wave": 1
  },
  {
    "id": "K10",
    "title": "Tests of the typed JSON aliases of erp_harness and erp_ci",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/json_types/test_json_types.py",
      "tests/ci/json_types/test_json_types.py"
    ],
    "brief": "D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md, 'Consequences') gives the harness its own typed JSON alias in erp_harness and in erp_ci, defined as a class attribute rather than at module level. Write tests/harness/json_types/test_json_types.py, a TestJsonTypes class importing erp_harness.models.json_types.JsonTypes, and tests/ci/json_types/test_json_types.py, a TestJsonTypes class importing erp_ci.models.json_types.JsonTypes. Each asserts that:\n- JsonTypes.Value and JsonTypes.Object are typing.TypeAliasType;\n- the members of JsonTypes.Value.__value__ include NoneType, bool, int, float and str, and a List and a Dict of the alias itself;\n- the origin of JsonTypes.Object.__value__ is dict with str keys.\nNo Any or object in an annotation, and no | union. Write to the interface of this task.\n\nInterface (the tests and the code meet on it): Module .claude/scripts/erp_harness/models/json_types.py (with .claude/scripts/erp_harness/models/__init__.py), and the same in .github/scripts/erp_ci/models/json_types.py (with .github/scripts/erp_ci/models/__init__.py):\n\nclass JsonTypes:\n    \"\"\"The typed JSON of the harness (D577). ...\"\"\"\n    type Value = Union[None, bool, int, float, str, List[Value], Dict[str, Value]]\n    type Object = Dict[str, JsonTypes.Value]\n\n- Callers write JsonTypes.Value for any JSON value and JsonTypes.Object for a JSON object, in place of Any, object and Dict[str, object].\n- No code at module level; standard library only.",
    "done_when": "`uv run ruff check tests/harness/json_types tests/ci/json_types` passes; the tests fail only because the two modules do not exist yet.",
    "interface": "Module .claude/scripts/erp_harness/models/json_types.py (with .claude/scripts/erp_harness/models/__init__.py), and the same in .github/scripts/erp_ci/models/json_types.py (with .github/scripts/erp_ci/models/__init__.py):\n\nclass JsonTypes:\n    \"\"\"The typed JSON of the harness (D577). ...\"\"\"\n    type Value = Union[None, bool, int, float, str, List[Value], Dict[str, Value]]\n    type Object = Dict[str, JsonTypes.Value]\n\n- Callers write JsonTypes.Value for any JSON value and JsonTypes.Object for a JSON object, in place of Any, object and Dict[str, object].\n- No code at module level; standard library only.",
    "wave": 1
  },
  {
    "id": "K11",
    "title": "Tests of the done tickets' document rewriter and of RepositoryPaths on docs/tickets/",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/harness/layout/paths/test_ticket_documents_rewriter.py",
      "tests/harness/layout/commands/test_rewrite_ticket_documents_command.py",
      "tests/layout/test_repository_paths.py"
    ],
    "brief": "The sources are D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consequences': T1.44 rewrites the documents of the done tickets, so that their check scripts still print nothing), D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md: the renamed paths are rewritten like the other moved paths) and acceptance criteria 3, 4 and 23 of docs/tickets/T1.44/TICKET.md.\n(1) tests/harness/layout/paths/test_ticket_documents_rewriter.py, a TestTicketDocumentsRewriter class. rewrite_text turns `backend/services/devops/src/x.py` into `backend/devops/src/x.py`, and leaves as it is a line that states the move (`backend/services/devops` moved to `backend/devops`). It replaces an old file path or an old dotted module of `moves` by the new one only as a whole path or name, never inside a longer name that starts with it, the longest first: for example `erp_platform.service.contracts.contract_service` becomes `erp_platform.service.contracts.contract`, and `contract_service_extra` is left. It is idempotent. rewrite_ticket rewrites the .md, .json and .yaml files of docs/tickets/<ID>/ in tmp_path, leaves other files and other tickets alone, and returns the changed paths sorted.\n(2) tests/harness/layout/commands/test_rewrite_ticket_documents_command.py, a TestRewriteTicketDocumentsCommand class that runs .claude/scripts/layout/rewrite_ticket_documents.py as a child process, with --root tmp_path. It rewrites the given tickets and prints each file. With --check it rewrites nothing and returns 1 when a file would change, 0 when none would. An unreadable or malformed moves file returns 2 with a message on stderr. A call without --ticket is a usage error.\n(3) tests/layout/test_repository_paths.py: the ticket documents are now scanned for retired paths. A TICKET.md naming the old services folder of `backend/services/x`, with no `backend/x` on its line, is a problem; one stating the move is not. A dead link in a ticket document is still not reported, and node_modules is still not scanned. test_the_repository_names_no_dead_path still runs on the whole repository.\nNo Any or object annotation (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md). Write to the interface of this task.\n\nInterface (the tests and the code meet on it): Module .claude/scripts/erp_harness/layout/paths/ticket_documents_rewriter.py:\n\nclass TicketDocumentsRewriter:\n    TICKETS: ClassVar[str] = \"docs/tickets\"\n    SUFFIXES: ClassVar[Tuple[str, ...]] = (\".md\", \".json\", \".yaml\")\n    def __init__(self, root: Path, moves: Dict[str, str], logger: Optional[Logger] = None) -> None\n    def rewrite_text(self, text: str) -> str\n    def rewrite_ticket(self, ticket: str) -> List[str]\n- rewrite_text: each line through RetiredLines().rewrite_line (erp_harness.layout.paths.retired_lines; `backend/services/<service>` becomes `backend/<service>`), then each key of `moves` (an old file path or dotted module) replaced by its value, longest key first, only where the key is not followed by a letter, a digit, \"_\" or \"-\"; idempotent.\n- rewrite_ticket(\"T1.20\"): rewrites in place every file with a suffix of SUFFIXES under <root>/docs/tickets/T1.20/, returns the relative paths of the changed files, sorted. A missing ticket folder returns [].\n\nModule .claude/scripts/erp_harness/layout/commands/rewrite_ticket_documents_command.py:\n\nclass RewriteTicketDocumentsCommand(HarnessCommand):   # erp_harness.commands.harness_command\n    def handle(self, argv: List[str]) -> int\n- Usage: rewrite_ticket_documents.py --moves <yaml> --ticket <ID> [--ticket <ID> ...] [--root <root>] [--check]. The moves file is YAML with one mapping `moves:` of old path or dotted module to new one.\n- Prints each rewritten file and returns 0; with --check rewrites nothing, prints each file that would change, returns 1 when any would, else 0; an unreadable or malformed moves file prints a message to stderr and returns 2; a usage error returns 2 (argparse).\n\nCommand file .claude/scripts/layout/rewrite_ticket_documents.py: the block of AGENT.md 'Harness code', running RewriteTicketDocumentsCommand().main(sys.argv[1:]).\n\n.claude/scripts/erp_harness/layout/paths/repository_paths.py: RepositoryPaths keeps its constructor and public methods (scanned_files, link_problems, build_path_problems, retired_path_problems, problems); retired_path_problems() now reads docs/tickets/ too; link_problems() still leaves docs/tickets/ out.",
    "done_when": "`uv run ruff check tests/harness/layout/paths tests/harness/layout/commands tests/layout/test_repository_paths.py` passes; the new tests fail only because the rewriter, its command and the RepositoryPaths change do not exist yet.",
    "interface": "Module .claude/scripts/erp_harness/layout/paths/ticket_documents_rewriter.py:\n\nclass TicketDocumentsRewriter:\n    TICKETS: ClassVar[str] = \"docs/tickets\"\n    SUFFIXES: ClassVar[Tuple[str, ...]] = (\".md\", \".json\", \".yaml\")\n    def __init__(self, root: Path, moves: Dict[str, str], logger: Optional[Logger] = None) -> None\n    def rewrite_text(self, text: str) -> str\n    def rewrite_ticket(self, ticket: str) -> List[str]\n- rewrite_text: each line through RetiredLines().rewrite_line (erp_harness.layout.paths.retired_lines; `backend/services/<service>` becomes `backend/<service>`), then each key of `moves` (an old file path or dotted module) replaced by its value, longest key first, only where the key is not followed by a letter, a digit, \"_\" or \"-\"; idempotent.\n- rewrite_ticket(\"T1.20\"): rewrites in place every file with a suffix of SUFFIXES under <root>/docs/tickets/T1.20/, returns the relative paths of the changed files, sorted. A missing ticket folder returns [].\n\nModule .claude/scripts/erp_harness/layout/commands/rewrite_ticket_documents_command.py:\n\nclass RewriteTicketDocumentsCommand(HarnessCommand):   # erp_harness.commands.harness_command\n    def handle(self, argv: List[str]) -> int\n- Usage: rewrite_ticket_documents.py --moves <yaml> --ticket <ID> [--ticket <ID> ...] [--root <root>] [--check]. The moves file is YAML with one mapping `moves:` of old path or dotted module to new one.\n- Prints each rewritten file and returns 0; with --check rewrites nothing, prints each file that would change, returns 1 when any would, else 0; an unreadable or malformed moves file prints a message to stderr and returns 2; a usage error returns 2 (argparse).\n\nCommand file .claude/scripts/layout/rewrite_ticket_documents.py: the block of AGENT.md 'Harness code', running RewriteTicketDocumentsCommand().main(sys.argv[1:]).\n\n.claude/scripts/erp_harness/layout/paths/repository_paths.py: RepositoryPaths keeps its constructor and public methods (scanned_files, link_problems, build_path_problems, retired_path_problems, problems); retired_path_problems() now reads docs/tickets/ too; link_problems() still leaves docs/tickets/ out.",
    "wave": 1
  },
  {
    "id": "K12",
    "title": "Tests of tests/conventions/ without the transition lists",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/layouts/test_layout_pending.py",
      "tests/conventions/layouts/test_shapes_pending.py",
      "tests/conventions/layouts/test_new_layout_services.py",
      "tests/conventions/layouts/test_transition_removed.py",
      "tests/conventions/scanner/test_new_packages.py",
      "tests/conventions/scanner/test_convention_scanner.py",
      "tests/conventions/scanner/test_plugin_and_sdk_imports.py",
      "tests/conventions/scanner/test_shared_library_imports.py",
      "tests/conventions/scanner/test_shared_models_imports.py",
      "tests/conventions/shapes/test_grouped_files.py",
      "tests/conventions/shapes/test_shape_scanner.py",
      "tests/conventions/entities/test_entity_layer_scanner.py",
      "tests/conventions/entrypoints/test_command_line_scanner.py",
      "tests/conventions/shared_names/test_shared_name_scanner.py"
    ],
    "brief": "The transition of tests/conventions/ ends (acceptance criteria 1, 19 and 21 of docs/tickets/T1.44/TICKET.md). D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consequences') has T1.44 remove the list and the support of the old layout. D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md) takes devops out of ENTITY_LAYERS_PENDING. D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md) puts the entity files at service/<entity>/<entity>.py and storage/<entity>/<entity>.py, with the list of entity-named files in tests/conventions/helpers.py. Rewrite the tests first:\n- Delete tests/conventions/layouts/test_layout_pending.py and test_shapes_pending.py.\n- In the other listed test files, turn the fixtures that build a service at `backend/services/<service>` (now `backend/<service>`) into the D576 layout, a backend/<service>/ folder with its Dockerfile, and drop every test of a package skipped by a pending list.\n- In tests/conventions/entities/test_entity_layer_scanner.py, move the fixtures to the D579 names (`service/customer/customer.py`, `storage/customer/customer.py`), and add a case where a `customer_service.py` file is no entity file.\n- In tests/conventions/entrypoints/test_command_line_scanner.py, the fixture `client_service.py` becomes `client.py`.\n- Write tests/conventions/layouts/test_transition_removed.py, a TestTransitionRemoved class asserting that tests.conventions.helpers no longer defines LAYOUT_PENDING, SHAPES_PENDING, ENTITY_LAYERS_PENDING, SERVICES_FOLDER, layout_pending, shapes_pending or layout_converted. It also asserts that BACKEND_NON_SERVICE_FOLDERS is frozenset({\"models\", \"shared\"}); that no glob of SOURCE_GLOBS or TEST_GLOBS names the folder of `backend/services/*` (now `backend/*`); that service_folders(tmp_path) finds backend/<name>/ holding a Dockerfile and nothing else; that FORCED_ANNOTATIONS is a frozenset of strings; and that ENTITY_NAMED_FILES equals the four entries of the interface.\nKeep every other test of these files. No Any or object in an annotation (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md). Layout reference: docs/specs/06-decisions/technical/d438-repository-layout.md as revised by D576. Write to the interface of this task.\n\nInterface (the tests and the code meet on it): tests/conventions/helpers.py after the change:\n- Removed: SERVICES_FOLDER (the D438 folder of `backend/services/<service>`, now `backend/<service>`), LAYOUT_PENDING, SHAPES_PENDING, ENTITY_LAYERS_PENDING, layout_pending(), shapes_pending(), layout_converted(); the globs of `backend/services/*/src` and `backend/services/*/tests` (now `backend/*/src` and `backend/*/tests`) left out of SOURCE_GLOBS and TEST_GLOBS.\n- BACKEND_NON_SERVICE_FOLDERS: FrozenSet[str] = frozenset({\"models\", \"shared\"}).\n- Kept with the same signatures: ROOT, BACKEND_FOLDER, SERVICE_MARKER, PACKAGE_GLOBS, SOURCE_GLOBS, TEST_GLOBS, SHARED_MODELS_SOURCE, SHARED_LIBRARY_SOURCE_GLOB, PLUGIN_AND_SDK_SOURCE_GLOBS, SHARED_MODELS_PACKAGE, ALLOWED_IMPORTS, CLOSED_SERVICES, OPEN_SERVICE_LAYERS, PYDANTIC_BASES, THIRD_PARTY_ATTRIBUTES, RUNNABLE_BASES, ROUTER_NAME, ROUTER_CLASS, DEPENDENCIES_FILE, METHOD_BANNERS, FRONTEND_FOLDER, NPM_SCOPE, FOLDER_LIMIT, FOLDER_LIMIT_IGNORES, SKIPPED_FOLDERS, service_folders(root: Path) -> List[Path] (only the folders backend/<name>/ holding a Dockerfile, models and shared and hidden or _ folders left out), service_source_folders(root: Path) -> List[Path], package_folders(root: Path) -> List[Path], source_folders(root: Path) -> List[Path], package_test_folders(root: Path) -> List[Path], distribution_name(package_folder: Path) -> Optional[str], closed_service(package_folder: Path) -> bool.\n- Added: FORCED_ANNOTATIONS: FrozenSet[str], the names of the functions whose signature Python or a third-party base forces to name Any or object, one per line with a comment naming who forces it.\n- Added: ENTITY_NAMED_FILES: Dict[str, str], each file of backend/, plugins/ or sdk/ named after an entity whose own name ends in _service, _repository, _store, _response or _request (D579), its path relative to the root (POSIX) to the entity's class name, exactly: {\"backend/devops/src/erp_devops/models/requests/bug_or_feature_request.py\": \"BugOrFeatureRequest\", \"backend/devops/tests/models/requests/test_bug_or_feature_request.py\": \"BugOrFeatureRequest\", \"backend/models/src/erp_models/testing/stand_in/stand_in_request.py\": \"StandInRequest\", \"backend/models/tests/testing/stand_in/test_stand_in_request.py\": \"StandInRequest\"}.\n- EntityLayerScanner (tests/conventions/entities/entity_layer_scanner.py) keeps its public methods and signatures and finds the entity files under their D579 names: service/<entity>/<entity>.py holds <Entity>Service and storage/<entity>/<entity>.py holds <Entity>Repository; a file still named <entity>_service.py or <entity>_repository.py is no entity file.\n- The shape, exception and shared-name scanners keep their public methods and signatures and judge every package, with no pending list.\n\nAlso own tests/conventions/shared_names/test_shared_name_scanner.py (plan change approved by the person, 2026-12-02): its test test_a_package_pending_the_layout_is_skipped (line 142) expects backend/devops to be skipped through the pending-layout list, which this ticket removes (D576, D578). Rewrite it so a devops package is judged like any other package (its shared names are reported, no pending skip), and change nothing else in the file.",
    "done_when": "`uv run ruff check tests/conventions` passes; `uv run pytest tests/conventions/layouts/test_transition_removed.py tests/conventions/entities/test_entity_layer_scanner.py -n 2` fails only on what helpers.py and EntityLayerScanner still define or lack.",
    "interface": "tests/conventions/helpers.py after the change:\n- Removed: SERVICES_FOLDER (the D438 folder of `backend/services/<service>`, now `backend/<service>`), LAYOUT_PENDING, SHAPES_PENDING, ENTITY_LAYERS_PENDING, layout_pending(), shapes_pending(), layout_converted(); the globs of `backend/services/*/src` and `backend/services/*/tests` (now `backend/*/src` and `backend/*/tests`) left out of SOURCE_GLOBS and TEST_GLOBS.\n- BACKEND_NON_SERVICE_FOLDERS: FrozenSet[str] = frozenset({\"models\", \"shared\"}).\n- Kept with the same signatures: ROOT, BACKEND_FOLDER, SERVICE_MARKER, PACKAGE_GLOBS, SOURCE_GLOBS, TEST_GLOBS, SHARED_MODELS_SOURCE, SHARED_LIBRARY_SOURCE_GLOB, PLUGIN_AND_SDK_SOURCE_GLOBS, SHARED_MODELS_PACKAGE, ALLOWED_IMPORTS, CLOSED_SERVICES, OPEN_SERVICE_LAYERS, PYDANTIC_BASES, THIRD_PARTY_ATTRIBUTES, RUNNABLE_BASES, ROUTER_NAME, ROUTER_CLASS, DEPENDENCIES_FILE, METHOD_BANNERS, FRONTEND_FOLDER, NPM_SCOPE, FOLDER_LIMIT, FOLDER_LIMIT_IGNORES, SKIPPED_FOLDERS, service_folders(root: Path) -> List[Path] (only the folders backend/<name>/ holding a Dockerfile, models and shared and hidden or _ folders left out), service_source_folders(root: Path) -> List[Path], package_folders(root: Path) -> List[Path], source_folders(root: Path) -> List[Path], package_test_folders(root: Path) -> List[Path], distribution_name(package_folder: Path) -> Optional[str], closed_service(package_folder: Path) -> bool.\n- Added: FORCED_ANNOTATIONS: FrozenSet[str], the names of the functions whose signature Python or a third-party base forces to name Any or object, one per line with a comment naming who forces it.\n- Added: ENTITY_NAMED_FILES: Dict[str, str], each file of backend/, plugins/ or sdk/ named after an entity whose own name ends in _service, _repository, _store, _response or _request (D579), its path relative to the root (POSIX) to the entity's class name, exactly: {\"backend/devops/src/erp_devops/models/requests/bug_or_feature_request.py\": \"BugOrFeatureRequest\", \"backend/devops/tests/models/requests/test_bug_or_feature_request.py\": \"BugOrFeatureRequest\", \"backend/models/src/erp_models/testing/stand_in/stand_in_request.py\": \"StandInRequest\", \"backend/models/tests/testing/stand_in/test_stand_in_request.py\": \"StandInRequest\"}.\n- EntityLayerScanner (tests/conventions/entities/entity_layer_scanner.py) keeps its public methods and signatures and finds the entity files under their D579 names: service/<entity>/<entity>.py holds <Entity>Service and storage/<entity>/<entity>.py holds <Entity>Repository; a file still named <entity>_service.py or <entity>_repository.py is no entity file.\n- The shape, exception and shared-name scanners keep their public methods and signatures and judge every package, with no pending list.",
    "wave": 1
  },
  {
    "id": "K46",
    "title": "Tests of the D579 rule: no product file named after its layer or kind",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/file_names/test_layer_name_scanner.py",
      "tests/conventions/file_names/test_layer_names.py"
    ],
    "brief": "Write the tests of the twelfth new rule of tests/conventions/ (acceptance criteria 21 and 22 of docs/tickets/T1.44/TICKET.md), from D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md, 'Choice' and 'Consequences'). No Python file of backend/, plugins/ or sdk/, in src/ or tests/ and test files included, has a name that, without .py, ends in _service, _repository, _store, _response or _request, unless its path is listed in tests/conventions/helpers.py with the entity it is named after. A listed path that names no file is an error too, as the harness backlog's test does (TKT-33). (1) tests/conventions/file_names/test_layer_name_scanner.py: one TestLayerNameScanner class with fixture trees in tmp_path, built the way the other scanner tests of tests/conventions/ build packages: a service backend/<service>/ with its Dockerfile and pyproject.toml, a library backend/shared/<lib>/ with its pyproject.toml, a plugin plugins/<plugin>/ and sdk/. Parametrise the breaches over the five suffixes and over src/ and tests/: `service/customers/customer_service.py`, `storage/outbox_store.py`, `tests/service/customers/test_customer_service.py`, `api/problems/problem_response.py`, `schema/customer_request.py`. Cases that must pass: `service/customers/customer.py`; a path given in `listed`; a name that only contains a suffix (`service_level.py`, `request_context.py`); the structural names (`exceptions/customer_exceptions.py`, `exceptions/storage_errors.py`, `enums.py`, `conftest.py`, `helpers.py`); a file of the repository's tests/, of qa/, of .claude/ or of .github/ ending in a suffix (never read). listed_paths_missing reports a listed path that names no file, and not one that does. (2) tests/conventions/file_names/test_layer_names.py: a TestLayerNames class, parametrised over the two method names, asserting LayerNameScanner(ROOT).<rule>() == [] on the repository. Follow AGENT.md, Tests: one class a file, tests named as sentences, no Any or object annotation (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md), no | union. The folder tests/conventions/file_names/ is new: keep it under five files. Write to the interface of this task.\n\nInterface (the tests and the code meet on it): Module tests/conventions/file_names/layer_name_scanner.py (no base class):\n\nclass LayerNameScanner:\n    SUFFIXES: ClassVar[Tuple[str, ...]] = (\"_service\", \"_repository\", \"_store\", \"_response\", \"_request\")\n    def __init__(self, root: Path, listed: Optional[Dict[str, str]] = None) -> None   # listed defaults to tests.conventions.helpers.ENTITY_NAMED_FILES\n    def layer_named_files(self) -> List[str]\n    def listed_paths_missing(self) -> List[str]\n\n- Reads every .py file under the src/ and tests/ folders of every package of tests.conventions.helpers.package_folders(root) (backend/models, backend/shared/<lib>, backend/<service>, plugins/<plugin>, sdk); folders of tests.conventions.helpers.SKIPPED_FOLDERS left out. The repository's tests/, qa/, .claude/ and .github/ are never read.\n- layer_named_files: each such file whose name without \".py\" ends in one of SUFFIXES and whose path relative to root (POSIX) is not a key of `listed`; one text per file, \"<path relative to root> ends in <suffix>\", sorted.\n- listed_paths_missing: each key of `listed` that names no file under root; one text per key, \"<path> (<entity>) names no file\", sorted.\n- Both return [] when clean. Nothing is raised.\n\ntests.conventions.helpers.ENTITY_NAMED_FILES: Dict[str, str], path relative to the root to the entity's class name, exactly: {\"backend/devops/src/erp_devops/models/requests/bug_or_feature_request.py\": \"BugOrFeatureRequest\", \"backend/devops/tests/models/requests/test_bug_or_feature_request.py\": \"BugOrFeatureRequest\", \"backend/models/src/erp_models/testing/stand_in/stand_in_request.py\": \"StandInRequest\", \"backend/models/tests/testing/stand_in/test_stand_in_request.py\": \"StandInRequest\"}.\n\nModule tests/conventions/file_names/test_layer_names.py: class TestLayerNames, parametrised over the two method names, asserting LayerNameScanner(ROOT).<rule>() == [] (ROOT from tests.conventions.helpers).",
    "done_when": "`uv run ruff check tests/conventions/file_names` passes; `uv run pytest tests/conventions/file_names -n 2` fails only because tests.conventions.file_names.layer_name_scanner does not exist yet.",
    "interface": "Module tests/conventions/file_names/layer_name_scanner.py (no base class):\n\nclass LayerNameScanner:\n    SUFFIXES: ClassVar[Tuple[str, ...]] = (\"_service\", \"_repository\", \"_store\", \"_response\", \"_request\")\n    def __init__(self, root: Path, listed: Optional[Dict[str, str]] = None) -> None   # listed defaults to tests.conventions.helpers.ENTITY_NAMED_FILES\n    def layer_named_files(self) -> List[str]\n    def listed_paths_missing(self) -> List[str]\n\n- Reads every .py file under the src/ and tests/ folders of every package of tests.conventions.helpers.package_folders(root) (backend/models, backend/shared/<lib>, backend/<service>, plugins/<plugin>, sdk); folders of tests.conventions.helpers.SKIPPED_FOLDERS left out. The repository's tests/, qa/, .claude/ and .github/ are never read.\n- layer_named_files: each such file whose name without \".py\" ends in one of SUFFIXES and whose path relative to root (POSIX) is not a key of `listed`; one text per file, \"<path relative to root> ends in <suffix>\", sorted.\n- listed_paths_missing: each key of `listed` that names no file under root; one text per key, \"<path> (<entity>) names no file\", sorted.\n- Both return [] when clean. Nothing is raised.\n\ntests.conventions.helpers.ENTITY_NAMED_FILES: Dict[str, str], path relative to the root to the entity's class name, exactly: {\"backend/devops/src/erp_devops/models/requests/bug_or_feature_request.py\": \"BugOrFeatureRequest\", \"backend/devops/tests/models/requests/test_bug_or_feature_request.py\": \"BugOrFeatureRequest\", \"backend/models/src/erp_models/testing/stand_in/stand_in_request.py\": \"StandInRequest\", \"backend/models/tests/testing/stand_in/test_stand_in_request.py\": \"StandInRequest\"}.\n\nModule tests/conventions/file_names/test_layer_names.py: class TestLayerNames, parametrised over the two method names, asserting LayerNameScanner(ROOT).<rule>() == [] (ROOT from tests.conventions.helpers).",
    "wave": 1
  },
  {
    "id": "K50",
    "title": "Convention test: the logger is the last constructor argument",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/loggers/test_logger_argument_scanner.py",
      "tests/conventions/loggers/test_logger_arguments.py"
    ],
    "interface": "Module tests/conventions/loggers/logger_argument_scanner.py (no base class):\n\nclass LoggerArgumentScanner:\n    ASSIGNMENT: ClassVar[str] = \"self.logger = logger if logger else getLogger(__name__)\"\n    ANNOTATION: ClassVar[str] = \"Optional[Logger]\"\n    def __init__(self, root: Path) -> None\n    def breaches(self) -> List[str]\n\n- It reads every Python file under src/ of the packages of backend/ (services, backend/shared/*, backend/models excluded since models never log), plugins/*/src and sdk/src, skipping any models/ package.\n- A class logs when its body reads self.logger. Each breach is one string \"<path>:<line> <Class>: <reason>\", sorted, for:\n  1. a logging class whose __init__ does not take logger as its LAST parameter;\n  2. a logger parameter not annotated exactly Optional[Logger] or whose default is not None;\n  3. an __init__ that neither assigns self.logger with exactly ASSIGNMENT nor passes logger as the last argument of super().__init__(...);\n  4. a logging class with no __init__ of its own that no scanned class subclasses (a base class with no __init__ is allowed only when every scanned subclass that logs satisfies 1 to 3).",
    "brief": "Ticket T1.44 (docs/tickets/T1.44/TICKET.md), plan change asked by the person on 2026-12-01: AGENT.md 'Logging' says classes outside models that log take the logger as their last constructor argument, `logger: Optional[Logger] = None`, set with `self.logger = logger if logger else getLogger(__name__)`. No convention test enforces it, and the repository breaks it. Write the tests first: tests/conventions/loggers/test_logger_argument_scanner.py (one TestLoggerArgumentScanner class, fixtures built in tmp_path: one case per breach kind 1 to 4 of the interface that must be reported, and compliant cases that must not — the AGENT.md form, a class passing logger to super().__init__(logger), a base class without __init__ whose logging subclasses comply, a class that never reads self.logger, a models/ package) and tests/conventions/loggers/test_logger_arguments.py (one TestLoggerArguments class asserting LoggerArgumentScanner(repository root).breaches() == []). Follow the shape of the other folders of tests/conventions/ (e.g. tests/conventions/endpoints/). Module tests/conventions/loggers/logger_argument_scanner.py (no base class):\n\nclass LoggerArgumentScanner:\n    ASSIGNMENT: ClassVar[str] = \"self.logger = logger if logger else getLogger(__name__)\"\n    ANNOTATION: ClassVar[str] = \"Optional[Logger]\"\n    def __init__(self, root: Path) -> None\n    def breaches(self) -> List[str]\n\n- It reads every Python file under src/ of the packages of backend/ (services, backend/shared/*, backend/models excluded since models never log), plugins/*/src and sdk/src, skipping any models/ package.\n- A class logs when its body reads self.logger. Each breach is one string \"<path>:<line> <Class>: <reason>\", sorted, for:\n  1. a logging class whose __init__ does not take logger as its LAST parameter;\n  2. a logger parameter not annotated exactly Optional[Logger] or whose default is not None;\n  3. an __init__ that neither assigns self.logger with exactly ASSIGNMENT nor passes logger as the last argument of super().__init__(...);\n  4. a logging class with no __init__ of its own that no scanned class subclasses (a base class with no __init__ is allowed only when every scanned subclass that logs satisfies 1 to 3).",
    "done_when": "`uv run ruff check tests/conventions/loggers` passes; `uv run pytest tests/conventions/loggers -n 2` fails only because tests.conventions.loggers.logger_argument_scanner does not exist yet.",
    "wave": 1
  },
  {
    "id": "K52",
    "title": "Convention test: every Internal Helpers method starts with an underscore",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/banners/test_internal_helper_scanner.py",
      "tests/conventions/banners/test_internal_helpers.py"
    ],
    "brief": "Plan change approved by the person on 2026-12-01 (criterion 28): every method under a class's \"Internal Helpers Methods\" banner starts with an underscore (`_collect`, never `collect`), as in backend/devops/src/erp_devops/service/masking/masker.py, which breaks it today. Write the tests first. test_internal_helper_scanner.py drives InternalHelperScanner on fixture trees written under tmp_path: a helper without an underscore is reported as 'path:line Class.method', a helper with one is not, a public method above or below the banners is not, an async helper is checked like a sync one, a @field_validator placed under the banner is reported, a class without banners is ignored, and the result is sorted. test_internal_helpers.py runs the scanner on the repository root and asserts breaches() == [], with a message listing them. Interface (the tests and the code meet on it): Module tests/conventions/banners/internal_helper_scanner.py (no base class):\n\nclass InternalHelperScanner:\n    BANNER: ClassVar[str] = \"Internal Helpers Methods\"\n    PUBLIC_BANNER: ClassVar[str] = \"Publicly Exposed Methods\"\n    def __init__(self, root: Path) -> None\n    def breaches(self) -> List[str]\n\nbreaches() returns one 'path:line Class.method' per method (def or async def) declared after a class's 'Internal Helpers Methods' banner comment and before its 'Publicly Exposed Methods' banner (or the end of the class) whose name does not start with '_', sorted, for every Python file of backend/, plugins/, sdk/, tests/ and the harness (.claude/scripts, .claude/hooks, .claude/skills/*/scripts, .github/scripts), virtual environments and node_modules left out. A Pydantic validator (@field_validator, @model_validator) under that banner is a breach too: it is fixed by moving it above the banners, where AGENT.md's File shape puts validators, not by renaming it.",
    "done_when": "`uv run pytest tests/conventions/banners/test_internal_helper_scanner.py -n 2` fails only for want of the scanner module before K53 and passes after it; test_internal_helpers.py lists every breach of the repository.",
    "interface": "Module tests/conventions/banners/internal_helper_scanner.py (no base class):\n\nclass InternalHelperScanner:\n    BANNER: ClassVar[str] = \"Internal Helpers Methods\"\n    PUBLIC_BANNER: ClassVar[str] = \"Publicly Exposed Methods\"\n    def __init__(self, root: Path) -> None\n    def breaches(self) -> List[str]\n\nbreaches() returns one 'path:line Class.method' per method (def or async def) declared after a class's 'Internal Helpers Methods' banner comment and before its 'Publicly Exposed Methods' banner (or the end of the class) whose name does not start with '_', sorted, for every Python file of backend/, plugins/, sdk/, tests/ and the harness (.claude/scripts, .claude/hooks, .claude/skills/*/scripts, .github/scripts), virtual environments and node_modules left out. A Pydantic validator (@field_validator, @model_validator) under that banner is a breach too: it is fixed by moving it above the banners, where AGENT.md's File shape puts validators, not by renaming it.",
    "wave": 1
  },
  {
    "id": "K55",
    "title": "Tests of D580: one folder per entity, front-end entity folders, one module per purpose",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/entity_folders/test_entity_folder_scanner.py",
      "tests/conventions/entity_folders/test_entity_folders.py",
      "tests/conventions/front_ends/test_front_end_folder_scanner.py",
      "tests/conventions/front_ends/test_front_end_folders.py"
    ],
    "brief": "Write the tests of the three rules of D580 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md, Choice and Consequences). (1) Back end: below each layer folder (api/v1/, service/, storage/, models/, and below each kind folder of erp_models) of every package of backend/ (the services, backend/models, backend/shared/*), plugins/* and sdk/, in src/ and tests/, a folder holds only files whose name (test_ removed for a test file, _exceptions or _errors removed in an exceptions/ folder, judged against the folder above it) starts with the folder's entity: the folder's name made singular (ies to y, a final s dropped but for ss: request_budgets gives request_budget, audit stays audit). __init__.py, conftest.py, helpers.py and enums.py are always allowed. The folders about no entity are listed in NO_ENTITY_FOLDERS of tests/conventions/helpers.py (path to reason) and skipped, and a listed path that names no folder is reported. (2) Front ends: in every app of frontend/ that has a package.json and a src/ (frontend/packages/ left out), a file that sits directly in src/api/, src/components/, src/composables/, src/stores/, src/views/ or src/locales/ instead of in a sub-folder is reported. (3) In each such app's src/, two files of the same name, but index.ts, are reported with their paths. Scanner tests build fixtures in tmp_path, one per breach and one tree that passes; the repository tests assert the three lists are empty. Write to the interface of this task. (plan change approved by the person, 2026-12-02)",
    "done_when": "`uv run pytest tests/conventions/entity_folders tests/conventions/front_ends --collect-only -q` collects the tests; they fail only for want of the scanners before K56.",
    "interface": "Module tests/conventions/entity_folders/entity_folder_scanner.py:\n\nclass EntityFolderScanner:\n    def __init__(self, root: Path) -> None\n    def mixed_entity_folders(self) -> List[str]  # sorted \"<path of the file>: not of <entity>\"\n    def stale_no_entity_folders(self) -> List[str]  # sorted listed paths that name no folder\n\nModule tests/conventions/front_ends/front_end_folder_scanner.py:\n\nclass FrontEndFolderScanner:\n    def __init__(self, root: Path) -> None\n    def files_outside_entity_folders(self) -> List[str]  # sorted repo-relative paths\n    def duplicate_names(self) -> List[str]  # sorted \"<app>: <name>: <path>, <path>\"\n\ntests/conventions/helpers.py: NO_ENTITY_FOLDERS: Dict[str, str] (repo-relative folder path to the reason it is about no entity)",
    "wave": 1
  },
  {
    "id": "K68",
    "title": "Tests of the complete Google sections: Args, Returns and Raises",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/docstrings/completeness/test_docstring_completeness_scanner.py",
      "tests/conventions/docstrings/completeness/test_docstring_completeness.py"
    ],
    "brief": "Write the tests of a new rule of tests/conventions/, from AGENT.md 'Docstrings and comments' (\"Use Args:, Returns: and Raises: wherever they apply\") and the Google sections of D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'). Scope: the same files as DocstringSectionScanner (tests/conventions/docstrings/docstring_section_scanner.py): every Python file of backend/, plugins/, sdk/ and the harness (.claude/scripts, .claude/hooks, .claude/skills/*/scripts, .github/scripts), tests left out. A function or method with a docstring is incomplete when: a parameter but self and cls (and *args, **kwargs by their names) is not listed under Args:; it returns a value (a return annotation other than None and NoReturn) and has neither Returns: nor Yields:; its own body (not a nested definition) holds a raise statement and it has no Raises:. A definition without a docstring is not judged here. test_docstring_completeness_scanner.py builds fixtures in tmp_path, one per breach and one complete docstring that passes, and asserts the exact entries; test_docstring_completeness.py asserts DocstringCompletenessScanner(ROOT).incomplete_docstrings() == [] on the repository. Write to the interface of this task. (plan change approved by the person, 2026-12-02)",
    "done_when": "`uv run pytest tests/conventions/docstrings/completeness --collect-only -q` collects the tests; the scanner tests fail only for want of the scanner (ImportError) before K69.",
    "interface": "Module tests/conventions/docstrings/completeness/docstring_completeness_scanner.py:\n\nclass DocstringCompletenessScanner:\n    def __init__(self, root: Path) -> None\n    def incomplete_docstrings(self) -> List[str]  # sorted entries \"<repo-relative path>:<line> <name>: missing <Args (a, b)|Returns|Raises>[, ...]\"",
    "wave": 1
  },
  {
    "id": "K13",
    "title": "DocstringSectionScanner: only Google sections after the summary line",
    "agent": "implementer",
    "depends_on": [
      "K03"
    ],
    "files": [
      "tests/conventions/docstrings/docstring_section_scanner.py"
    ],
    "brief": "Write tests/conventions/docstrings/docstring_section_scanner.py to the interface of this task, so that tests/conventions/docstrings/test_docstring_section_scanner.py passes (acceptance criterion 10 of docs/tickets/T1.44/TICKET.md; D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'). Take the shape of tests/conventions/entities/entity_layer_scanner.py: one class, ClassVar constants, the banners, and docstrings of its own that follow the rule it enforces. No Any or object annotation and no | union. Read the docstrings with ast, and their indentation with inspect.cleandoc. test_docstring_sections.py fails on the repository until the sweep tasks have rewritten the docstrings, which is expected. Keep each offender text short and precise so that the sweeps can use it.\n\nInterface (the tests and the code meet on it): Module tests/conventions/docstrings/docstring_section_scanner.py (no base class):\n\nclass DocstringSectionScanner:\n    GOOGLE_SECTIONS: ClassVar[Tuple[str, ...]] = (\"Attributes:\", \"Args:\", \"Returns:\", \"Yields:\", \"Raises:\", \"Notes:\")\n    FORM_FEED: ClassVar[str] = \"\\f\"\n    def __init__(self, root: Path) -> None\n    def prose_outside_sections(self) -> List[str]\n\n- Reads every module, class, function and method docstring (nested ones included) of the src folders of every package (tests.conventions.helpers.source_folders(root)) and of every harness file (tests.conventions.harness.harness_files.HarnessFiles(root).all_files()); every tests folder is left out.\n- The first line is the summary. After it, every non-blank line at the docstring's own indentation must be one of GOOGLE_SECTIONS; lines indented under a header belong to it.\n- In a docstring holding a line equal to FORM_FEED once stripped (an endpoint's), the lines before that line are its OpenAPI description and are allowed.\n- Returns one text per offending docstring, \"<path relative to root>:<line> <name>: <first offending line, stripped, cut to 60 characters>\", sorted; [] when clean. Nothing is raised.\n\nModule tests/conventions/docstrings/test_docstring_sections.py: class TestDocstringSections asserting DocstringSectionScanner(ROOT).prose_outside_sections() == [].",
    "done_when": "`uv run pytest tests/conventions/docstrings/test_docstring_section_scanner.py -n 2` passes and `uv run ruff check tests/conventions/docstrings` passes.",
    "interface": "Module tests/conventions/docstrings/docstring_section_scanner.py (no base class):\n\nclass DocstringSectionScanner:\n    GOOGLE_SECTIONS: ClassVar[Tuple[str, ...]] = (\"Attributes:\", \"Args:\", \"Returns:\", \"Yields:\", \"Raises:\", \"Notes:\")\n    FORM_FEED: ClassVar[str] = \"\\f\"\n    def __init__(self, root: Path) -> None\n    def prose_outside_sections(self) -> List[str]\n\n- Reads every module, class, function and method docstring (nested ones included) of the src folders of every package (tests.conventions.helpers.source_folders(root)) and of every harness file (tests.conventions.harness.harness_files.HarnessFiles(root).all_files()); every tests folder is left out.\n- The first line is the summary. After it, every non-blank line at the docstring's own indentation must be one of GOOGLE_SECTIONS; lines indented under a header belong to it.\n- In a docstring holding a line equal to FORM_FEED once stripped (an endpoint's), the lines before that line are its OpenAPI description and are allowed.\n- Returns one text per offending docstring, \"<path relative to root>:<line> <name>: <first offending line, stripped, cut to 60 characters>\", sorted; [] when clean. Nothing is raised.\n\nModule tests/conventions/docstrings/test_docstring_sections.py: class TestDocstringSections asserting DocstringSectionScanner(ROOT).prose_outside_sections() == [].",
    "wave": 2
  },
  {
    "id": "K14",
    "title": "EndpointScanner: async endpoints and the \\f docstring",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      "tests/conventions/endpoints/endpoint_scanner.py"
    ],
    "brief": "Write tests/conventions/endpoints/endpoint_scanner.py to the interface of this task, so that the tests of tests/conventions/endpoints/ pass (acceptance criteria 8 and 9 of docs/tickets/T1.44/TICKET.md; D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'). Follow the shape of tests/conventions/entities/entity_layer_scanner.py: one class, ClassVar constants above the constructor, the two banners, and Google docstrings with only sections after the summary line. No Any or object annotation and no | union. Use ast. Once Python reads a docstring, its \\f is the form-feed character. test_endpoints.py runs the rules on the repository. If an endpoint of backend/devops or backend/platform breaks a rule, report it in your result for the sweep task of that package (K27 or K35) rather than changing its code.\n\nInterface (the tests and the code meet on it): Module tests/conventions/endpoints/endpoint_scanner.py (no base class):\n\nclass EndpointScanner:\n    ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"get\", \"post\", \"put\", \"patch\", \"delete\", \"head\", \"options\", \"api_route\", \"websocket\"})\n    FORM_FEED: ClassVar[str] = \"\\f\"\n    GOOGLE_SECTIONS: ClassVar[Tuple[str, ...]] = (\"Attributes:\", \"Args:\", \"Returns:\", \"Yields:\", \"Raises:\", \"Notes:\")\n    def __init__(self, root: Path) -> None\n    def sync_endpoints(self) -> List[str]\n    def endpoint_docstrings_without_form_feed(self) -> List[str]\n    def form_feeds_outside_endpoints(self) -> List[str]\n\n- An endpoint is a module-level function of a file under <service>/src/<pkg>/api/ of a service found by tests.conventions.helpers.service_folders(root) (a folder backend/<name>/ holding a Dockerfile), decorated with @<name>.<one of ROUTE_METHODS>(...).\n- sync_endpoints: each endpoint written `def`, not `async def`.\n- endpoint_docstrings_without_form_feed: each endpoint with no docstring, or whose docstring has no line equal to FORM_FEED once stripped, or no non-blank line before it, or, after it, a non-blank line at the docstring's own indentation that is not one of GOOGLE_SECTIONS (lines indented under a header belong to it).\n- form_feeds_outside_endpoints: each module, class, function or method docstring holding FORM_FEED that is not an endpoint's, in the src folders of every package (tests.conventions.helpers.source_folders(root)) and in every harness file (tests.conventions.harness.harness_files.HarnessFiles(root).all_files()); tests folders left out.\n- Each method returns one text per offender, \"<path relative to root>:<line> <reason>\", sorted; [] when clean. Nothing is raised.\n\nModule tests/conventions/endpoints/test_endpoints.py: class TestEndpoints, parametrised over the three method names, asserting EndpointScanner(ROOT).<rule>() == [] (ROOT from tests.conventions.helpers).",
    "done_when": "`uv run pytest tests/conventions/endpoints/test_endpoint_scanner.py -n 2` passes and `uv run ruff check tests/conventions/endpoints` passes.",
    "interface": "Module tests/conventions/endpoints/endpoint_scanner.py (no base class):\n\nclass EndpointScanner:\n    ROUTE_METHODS: ClassVar[FrozenSet[str]] = frozenset({\"get\", \"post\", \"put\", \"patch\", \"delete\", \"head\", \"options\", \"api_route\", \"websocket\"})\n    FORM_FEED: ClassVar[str] = \"\\f\"\n    GOOGLE_SECTIONS: ClassVar[Tuple[str, ...]] = (\"Attributes:\", \"Args:\", \"Returns:\", \"Yields:\", \"Raises:\", \"Notes:\")\n    def __init__(self, root: Path) -> None\n    def sync_endpoints(self) -> List[str]\n    def endpoint_docstrings_without_form_feed(self) -> List[str]\n    def form_feeds_outside_endpoints(self) -> List[str]\n\n- An endpoint is a module-level function of a file under <service>/src/<pkg>/api/ of a service found by tests.conventions.helpers.service_folders(root) (a folder backend/<name>/ holding a Dockerfile), decorated with @<name>.<one of ROUTE_METHODS>(...).\n- sync_endpoints: each endpoint written `def`, not `async def`.\n- endpoint_docstrings_without_form_feed: each endpoint with no docstring, or whose docstring has no line equal to FORM_FEED once stripped, or no non-blank line before it, or, after it, a non-blank line at the docstring's own indentation that is not one of GOOGLE_SECTIONS (lines indented under a header belong to it).\n- form_feeds_outside_endpoints: each module, class, function or method docstring holding FORM_FEED that is not an endpoint's, in the src folders of every package (tests.conventions.helpers.source_folders(root)) and in every harness file (tests.conventions.harness.harness_files.HarnessFiles(root).all_files()); tests folders left out.\n- Each method returns one text per offender, \"<path relative to root>:<line> <reason>\", sorted; [] when clean. Nothing is raised.\n\nModule tests/conventions/endpoints/test_endpoints.py: class TestEndpoints, parametrised over the three method names, asserting EndpointScanner(ROOT).<rule>() == [] (ROOT from tests.conventions.helpers).",
    "wave": 2
  },
  {
    "id": "K15",
    "title": "EntityOperationScanner: the D578 operation traits",
    "agent": "implementer",
    "depends_on": [
      "K05"
    ],
    "files": [
      "tests/conventions/entities/operations/entity_operation_scanner.py"
    ],
    "brief": "Write tests/conventions/entities/operations/entity_operation_scanner.py to the interface of this task, so that test_entity_operation_scanner.py passes (acceptance criteria 12 to 14 of docs/tickets/T1.44/TICKET.md). The sources are D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md, 'Choice'), the layout of D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) and the file names of D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md). Find service and repository classes by their class name and their layer folder, never by file name, and import no pending list. One class, ClassVars, the banners, Google docstrings with only sections after the summary, no Any or object annotation, no | union. If test_entity_operations.py fails on the repository, report the offenders in your result for the sweep task of their package (K27 devops, K35 platform, K37 the shared entities library) rather than changing its code.\n\nInterface (the tests and the code meet on it): Module tests/conventions/entities/operations/entity_operation_scanner.py (no base class):\n\nclass EntityOperationScanner:\n    SERVICE_OPERATIONS: ClassVar[Tuple[str, ...]] = (\"create\", \"get\", \"update\", \"delete\", \"list\")\n    REPOSITORY_OPERATIONS: ClassVar[Tuple[str, ...]] = (\"create\", \"read\", \"update\", \"delete\", \"list\")\n    UNSUPPORTED_HELPER: ClassVar[str] = \"_unsupported\"\n    RAISING_HELPER: ClassVar[str] = \"_not_supported\"\n    UNSUPPORTED_ERROR: ClassVar[str] = \"SEOperationNotSupportedError\"\n    def __init__(self, root: Path) -> None\n    def sync_operations(self) -> List[str]\n    def misnamed_reads(self) -> List[str]\n    def raising_unsupported_helpers(self) -> List[str]\n    def unsupported_bodies(self) -> List[str]\n\n- Service classes: every module-level class whose name ends in `Service` in a module under src/<pkg>/service/ of every service found by tests.conventions.helpers.service_folders(root) (D579 names the file after its entity: service/<entity>/<entity>.py), and every class named BaseService in a src folder of tests.conventions.helpers.source_folders(root). Repository classes: every module-level class whose name ends in `Repository` in a module under src/<pkg>/storage/ of those services, and every class named BaseRepository. File names are never used to find them.\n- sync_operations: an operation of SERVICE_OPERATIONS in a service class, or of REPOSITORY_OPERATIONS in a repository class, written `def`.\n- misnamed_reads: a service class with a method `read`, a repository class with a method `get`.\n- raising_unsupported_helpers: a method named UNSUPPORTED_HELPER, in any class of any src folder, that holds a `raise` or has no `return <value>`.\n- unsupported_bodies: an operation that raises UNSUPPORTED_ERROR or calls self._unsupported and whose body is not exactly an optional docstring then `raise self._unsupported(\"<its own name>\")`; and every call of a method named RAISING_HELPER.\n- Each method returns one text per offender, \"<path relative to root>:<line> <reason>\", sorted; [] when clean. Nothing is raised.\n\nModule tests/conventions/entities/operations/test_entity_operations.py: class TestEntityOperations, parametrised over the four method names, asserting EntityOperationScanner(ROOT).<rule>() == [].",
    "done_when": "`uv run pytest tests/conventions/entities/operations/test_entity_operation_scanner.py -n 2` passes and `uv run ruff check tests/conventions/entities/operations` passes.",
    "interface": "Module tests/conventions/entities/operations/entity_operation_scanner.py (no base class):\n\nclass EntityOperationScanner:\n    SERVICE_OPERATIONS: ClassVar[Tuple[str, ...]] = (\"create\", \"get\", \"update\", \"delete\", \"list\")\n    REPOSITORY_OPERATIONS: ClassVar[Tuple[str, ...]] = (\"create\", \"read\", \"update\", \"delete\", \"list\")\n    UNSUPPORTED_HELPER: ClassVar[str] = \"_unsupported\"\n    RAISING_HELPER: ClassVar[str] = \"_not_supported\"\n    UNSUPPORTED_ERROR: ClassVar[str] = \"SEOperationNotSupportedError\"\n    def __init__(self, root: Path) -> None\n    def sync_operations(self) -> List[str]\n    def misnamed_reads(self) -> List[str]\n    def raising_unsupported_helpers(self) -> List[str]\n    def unsupported_bodies(self) -> List[str]\n\n- Service classes: every module-level class whose name ends in `Service` in a module under src/<pkg>/service/ of every service found by tests.conventions.helpers.service_folders(root) (D579 names the file after its entity: service/<entity>/<entity>.py), and every class named BaseService in a src folder of tests.conventions.helpers.source_folders(root). Repository classes: every module-level class whose name ends in `Repository` in a module under src/<pkg>/storage/ of those services, and every class named BaseRepository. File names are never used to find them.\n- sync_operations: an operation of SERVICE_OPERATIONS in a service class, or of REPOSITORY_OPERATIONS in a repository class, written `def`.\n- misnamed_reads: a service class with a method `read`, a repository class with a method `get`.\n- raising_unsupported_helpers: a method named UNSUPPORTED_HELPER, in any class of any src folder, that holds a `raise` or has no `return <value>`.\n- unsupported_bodies: an operation that raises UNSUPPORTED_ERROR or calls self._unsupported and whose body is not exactly an optional docstring then `raise self._unsupported(\"<its own name>\")`; and every call of a method named RAISING_HELPER.\n- Each method returns one text per offender, \"<path relative to root>:<line> <reason>\", sorted; [] when clean. Nothing is raised.\n\nModule tests/conventions/entities/operations/test_entity_operations.py: class TestEntityOperations, parametrised over the four method names, asserting EntityOperationScanner(ROOT).<rule>() == [].",
    "wave": 2
  },
  {
    "id": "K16",
    "title": "EntityWiringScanner: the D578 wiring traits",
    "agent": "implementer",
    "depends_on": [
      "K06"
    ],
    "files": [
      "tests/conventions/entities/wiring/entity_wiring_scanner.py"
    ],
    "brief": "Write tests/conventions/entities/wiring/entity_wiring_scanner.py to the interface of this task, so that test_entity_wiring_scanner.py passes (acceptance criteria 15 to 18 of docs/tickets/T1.44/TICKET.md). The sources are D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md, 'Choice' and 'Consequences'), the layout of D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) and the file names of D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md). Find entity classes by their class name and their layer folder, never by file name, with no pending list. One class, ClassVars, the banners, Google docstrings with only sections after the summary, no Any or object annotation, no | union. Read the Notes: section of a class docstring with inspect.cleandoc. If test_entity_wiring.py fails on the repository, report the offenders in your result for the sweep task of their package (K27, K35, K37, K40 or K41) rather than changing its code.\n\nInterface (the tests and the code meet on it): Module tests/conventions/entities/wiring/entity_wiring_scanner.py (no base class):\n\nclass EntityWiringScanner:\n    SERVICE_OPERATIONS: ClassVar[Tuple[str, ...]] = (\"create\", \"get\", \"update\", \"delete\", \"list\")\n    REPOSITORY_OPERATIONS: ClassVar[Tuple[str, ...]] = (\"create\", \"read\", \"update\", \"delete\", \"list\")\n    LOGGER_PARAMETER: ClassVar[str] = \"logger\"\n    LOGGER_ANNOTATION: ClassVar[str] = \"Optional[Logger]\"\n    FORBIDDEN_ATTRIBUTE: ClassVar[str] = \"repository\"\n    REPOSITORY_SUFFIX: ClassVar[str] = \"Repository\"\n    UNSUPPORTED_TESTS: ClassVar[str] = \"test_unsupported_operations.py\"\n    def __init__(self, root: Path) -> None\n    def constructors_without_logger(self) -> List[str]\n    def repositories_not_injected(self) -> List[str]\n    def notes_missing_operations(self) -> List[str]\n    def missing_unsupported_tests(self) -> List[str]\n\n- Entity classes: every module-level class whose name ends in `Service` in a module under src/<pkg>/service/, and every module-level class whose name ends in `Repository` in a module under src/<pkg>/storage/, of every service found by tests.conventions.helpers.service_folders(root) (D579 files: service/<entity>/<entity>.py, storage/<entity>/<entity>.py). File names are never used to find them.\n- constructors_without_logger: an entity class without its own __init__, or whose last parameter is not `logger` annotated Optional[Logger] with default None; and every class named BaseService or BaseRepository in a src folder (tests.conventions.helpers.source_folders(root)) that defines __init__.\n- repositories_not_injected: in a service class, an attribute named FORBIDDEN_ATTRIBUTE; and a call of a name ending in REPOSITORY_SUFFIX that is not the fallback of `self.<attr> = <param> if <param> else <X>Repository(...)` in __init__, where <param> is a parameter annotated Optional[<X>Repository] with default None.\n- notes_missing_operations: an entity class whose docstring's Notes: section does not name, as ``<name>``, each of its unsupported operations (an operation whose body is `raise self._unsupported(...)`) and, for a service, each public method beyond SERVICE_OPERATIONS.\n- missing_unsupported_tests: an entity class with at least one unsupported operation and no UNSUPPORTED_TESTS file, under <service>/tests/ in the folder that mirrors the class's module folder (tests/service/<entity>/ for service/<entity>/<entity>.py, tests/storage/<entity>/ for storage/<entity>/<entity>.py) or one of its sub-folders, that holds both `pytest.mark.parametrize` and `SEOperationNotSupportedError`.\n- Each method returns one text per offender, \"<path relative to root>:<line> <reason>\", sorted; [] when clean. Nothing is raised.\n\nModule tests/conventions/entities/wiring/test_entity_wiring.py: class TestEntityWiring, parametrised over the four method names, asserting EntityWiringScanner(ROOT).<rule>() == [].",
    "done_when": "`uv run pytest tests/conventions/entities/wiring/test_entity_wiring_scanner.py -n 2` passes and `uv run ruff check tests/conventions/entities/wiring` passes.",
    "interface": "Module tests/conventions/entities/wiring/entity_wiring_scanner.py (no base class):\n\nclass EntityWiringScanner:\n    SERVICE_OPERATIONS: ClassVar[Tuple[str, ...]] = (\"create\", \"get\", \"update\", \"delete\", \"list\")\n    REPOSITORY_OPERATIONS: ClassVar[Tuple[str, ...]] = (\"create\", \"read\", \"update\", \"delete\", \"list\")\n    LOGGER_PARAMETER: ClassVar[str] = \"logger\"\n    LOGGER_ANNOTATION: ClassVar[str] = \"Optional[Logger]\"\n    FORBIDDEN_ATTRIBUTE: ClassVar[str] = \"repository\"\n    REPOSITORY_SUFFIX: ClassVar[str] = \"Repository\"\n    UNSUPPORTED_TESTS: ClassVar[str] = \"test_unsupported_operations.py\"\n    def __init__(self, root: Path) -> None\n    def constructors_without_logger(self) -> List[str]\n    def repositories_not_injected(self) -> List[str]\n    def notes_missing_operations(self) -> List[str]\n    def missing_unsupported_tests(self) -> List[str]\n\n- Entity classes: every module-level class whose name ends in `Service` in a module under src/<pkg>/service/, and every module-level class whose name ends in `Repository` in a module under src/<pkg>/storage/, of every service found by tests.conventions.helpers.service_folders(root) (D579 files: service/<entity>/<entity>.py, storage/<entity>/<entity>.py). File names are never used to find them.\n- constructors_without_logger: an entity class without its own __init__, or whose last parameter is not `logger` annotated Optional[Logger] with default None; and every class named BaseService or BaseRepository in a src folder (tests.conventions.helpers.source_folders(root)) that defines __init__.\n- repositories_not_injected: in a service class, an attribute named FORBIDDEN_ATTRIBUTE; and a call of a name ending in REPOSITORY_SUFFIX that is not the fallback of `self.<attr> = <param> if <param> else <X>Repository(...)` in __init__, where <param> is a parameter annotated Optional[<X>Repository] with default None.\n- notes_missing_operations: an entity class whose docstring's Notes: section does not name, as ``<name>``, each of its unsupported operations (an operation whose body is `raise self._unsupported(...)`) and, for a service, each public method beyond SERVICE_OPERATIONS.\n- missing_unsupported_tests: an entity class with at least one unsupported operation and no UNSUPPORTED_TESTS file, under <service>/tests/ in the folder that mirrors the class's module folder (tests/service/<entity>/ for service/<entity>/<entity>.py, tests/storage/<entity>/ for storage/<entity>/<entity>.py) or one of its sub-folders, that holds both `pytest.mark.parametrize` and `SEOperationNotSupportedError`.\n- Each method returns one text per offender, \"<path relative to root>:<line> <reason>\", sorted; [] when clean. Nothing is raised.\n\nModule tests/conventions/entities/wiring/test_entity_wiring.py: class TestEntityWiring, parametrised over the four method names, asserting EntityWiringScanner(ROOT).<rule>() == [].",
    "wave": 2
  },
  {
    "id": "K18",
    "title": "The typed JSON alias of erp_harness and erp_ci",
    "agent": "implementer",
    "depends_on": [
      "K10"
    ],
    "files": [
      ".claude/scripts/erp_harness/models/__init__.py",
      ".claude/scripts/erp_harness/models/json_types.py",
      ".github/scripts/erp_ci/models/__init__.py",
      ".github/scripts/erp_ci/models/json_types.py"
    ],
    "brief": "Create the typed JSON alias that D577 asks for in the harness (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md, 'Consequences': the harness gets its own typed JSON alias in erp_harness and erp_ci, defined as a class attribute rather than at module level). Write two modules to the interface of this task, one class each. Use PEP 695 `type` statements in the class body and the standard library only. Give the class a Google docstring, a summary then only Attributes: and Notes:, and the file no module docstring (AGENT.md 'Harness code'). Check that `uv run mypy` accepts a function annotated with JsonTypes.Value and JsonTypes.Object: write a scratch check in your own scratch folder, then remove it. The sweep tasks use this interface, so if mypy refuses the class-scoped recursive alias, stop and report it in blocked_by with the mypy message rather than choosing another shape.\n\nInterface (the tests and the code meet on it): Module .claude/scripts/erp_harness/models/json_types.py (with .claude/scripts/erp_harness/models/__init__.py), and the same in .github/scripts/erp_ci/models/json_types.py (with .github/scripts/erp_ci/models/__init__.py):\n\nclass JsonTypes:\n    \"\"\"The typed JSON of the harness (D577). ...\"\"\"\n    type Value = Union[None, bool, int, float, str, List[Value], Dict[str, Value]]\n    type Object = Dict[str, JsonTypes.Value]\n\n- Callers write JsonTypes.Value for any JSON value and JsonTypes.Object for a JSON object, in place of Any, object and Dict[str, object].\n- No code at module level; standard library only.",
    "done_when": "`uv run pytest tests/harness/json_types tests/ci/json_types -n 2` passes and `uv run ruff check .claude/scripts/erp_harness/models .github/scripts/erp_ci/models` passes.",
    "interface": "Module .claude/scripts/erp_harness/models/json_types.py (with .claude/scripts/erp_harness/models/__init__.py), and the same in .github/scripts/erp_ci/models/json_types.py (with .github/scripts/erp_ci/models/__init__.py):\n\nclass JsonTypes:\n    \"\"\"The typed JSON of the harness (D577). ...\"\"\"\n    type Value = Union[None, bool, int, float, str, List[Value], Dict[str, Value]]\n    type Object = Dict[str, JsonTypes.Value]\n\n- Callers write JsonTypes.Value for any JSON value and JsonTypes.Object for a JSON object, in place of Any, object and Dict[str, object].\n- No code at module level; standard library only.",
    "wave": 2
  },
  {
    "id": "K19",
    "title": "Remove the transition lists from tests/conventions/, add the forced and entity-named lists",
    "agent": "implementer",
    "depends_on": [
      "K12"
    ],
    "files": [
      "tests/conventions/helpers.py",
      "tests/conventions/shapes/shape_scanner.py",
      "tests/conventions/entities/entity_layer_scanner.py",
      "tests/conventions/shared_names/shared_name_scanner.py",
      "tests/conventions/exceptions/exception_scanner.py"
    ],
    "brief": "End the transition of D576 in tests/conventions/ (acceptance criteria 1, 11, 19 and 21 of docs/tickets/T1.44/TICKET.md). The sources are D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consequences': T1.44 removes the list and the support of the old layout), D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md: devops leaves ENTITY_LAYERS_PENDING, so that the layer rules of T1.39 judge it), D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md) and D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md).\n- In tests/conventions/helpers.py, remove SERVICES_FOLDER, LAYOUT_PENDING, SHAPES_PENDING, ENTITY_LAYERS_PENDING and the functions layout_pending, shapes_pending and layout_converted.\n- Drop \"services\" from BACKEND_NON_SERVICE_FOLDERS, and the globs of `backend/services/*/src` and `backend/services/*/tests` (now `backend/*/src` and `backend/*/tests`) from SOURCE_GLOBS and TEST_GLOBS. service_folders reads only backend/<name>/ holding a Dockerfile.\n- Rewrite the comments and docstrings of the file, each detail under Notes:.\n- Add FORCED_ANNOTATIONS. Find with grep every signature of backend/, plugins/, sdk/, tests/ and the harness that Python or a third-party base forces to name object or Any (__eq__, __ne__, the __exit__ of a context manager, a pydantic or logging override...). List each function name once, with a comment naming who forces it, and only what cannot be written otherwise.\n- Add ENTITY_NAMED_FILES with exactly the four entries of the interface.\n- Make EntityLayerScanner find the entity files under their D579 names.\n- Update the four scanners so that they judge every package with no pending list, with the same public methods.\nThe renames of K48 and K49 run in the same wave, so the whole-repository rules (test_entity_layers.py and the like) may still fail on the old names or on devops's shape: list those failures in your result for their owners (K27, K35, K37) and never work around them. Write to the interface of this task.\n\nInterface (the tests and the code meet on it): tests/conventions/helpers.py after the change:\n- Removed: SERVICES_FOLDER (the D438 folder of `backend/services/<service>`, now `backend/<service>`), LAYOUT_PENDING, SHAPES_PENDING, ENTITY_LAYERS_PENDING, layout_pending(), shapes_pending(), layout_converted(); the globs of `backend/services/*/src` and `backend/services/*/tests` (now `backend/*/src` and `backend/*/tests`) left out of SOURCE_GLOBS and TEST_GLOBS.\n- BACKEND_NON_SERVICE_FOLDERS: FrozenSet[str] = frozenset({\"models\", \"shared\"}).\n- Kept with the same signatures: ROOT, BACKEND_FOLDER, SERVICE_MARKER, PACKAGE_GLOBS, SOURCE_GLOBS, TEST_GLOBS, SHARED_MODELS_SOURCE, SHARED_LIBRARY_SOURCE_GLOB, PLUGIN_AND_SDK_SOURCE_GLOBS, SHARED_MODELS_PACKAGE, ALLOWED_IMPORTS, CLOSED_SERVICES, OPEN_SERVICE_LAYERS, PYDANTIC_BASES, THIRD_PARTY_ATTRIBUTES, RUNNABLE_BASES, ROUTER_NAME, ROUTER_CLASS, DEPENDENCIES_FILE, METHOD_BANNERS, FRONTEND_FOLDER, NPM_SCOPE, FOLDER_LIMIT, FOLDER_LIMIT_IGNORES, SKIPPED_FOLDERS, service_folders(root: Path) -> List[Path] (only the folders backend/<name>/ holding a Dockerfile, models and shared and hidden or _ folders left out), service_source_folders(root: Path) -> List[Path], package_folders(root: Path) -> List[Path], source_folders(root: Path) -> List[Path], package_test_folders(root: Path) -> List[Path], distribution_name(package_folder: Path) -> Optional[str], closed_service(package_folder: Path) -> bool.\n- Added: FORCED_ANNOTATIONS: FrozenSet[str], the names of the functions whose signature Python or a third-party base forces to name Any or object, one per line with a comment naming who forces it.\n- Added: ENTITY_NAMED_FILES: Dict[str, str], each file of backend/, plugins/ or sdk/ named after an entity whose own name ends in _service, _repository, _store, _response or _request (D579), its path relative to the root (POSIX) to the entity's class name, exactly: {\"backend/devops/src/erp_devops/models/requests/bug_or_feature_request.py\": \"BugOrFeatureRequest\", \"backend/devops/tests/models/requests/test_bug_or_feature_request.py\": \"BugOrFeatureRequest\", \"backend/models/src/erp_models/testing/stand_in/stand_in_request.py\": \"StandInRequest\", \"backend/models/tests/testing/stand_in/test_stand_in_request.py\": \"StandInRequest\"}.\n- EntityLayerScanner (tests/conventions/entities/entity_layer_scanner.py) keeps its public methods and signatures and finds the entity files under their D579 names: service/<entity>/<entity>.py holds <Entity>Service and storage/<entity>/<entity>.py holds <Entity>Repository; a file still named <entity>_service.py or <entity>_repository.py is no entity file.\n- The shape, exception and shared-name scanners keep their public methods and signatures and judge every package, with no pending list.",
    "done_when": "`uv run pytest tests/conventions/layouts tests/conventions/scanner tests/conventions/shapes/test_shape_scanner.py tests/conventions/entities/test_entity_layer_scanner.py tests/conventions/exceptions/test_exception_scanner.py tests/conventions/shared_names/test_shared_name_scanner.py -n 2` passes and `grep -rn 'LAYOUT_PENDING\\|SHAPES_PENDING\\|ENTITY_LAYERS_PENDING' tests/` prints nothing.",
    "interface": "tests/conventions/helpers.py after the change:\n- Removed: SERVICES_FOLDER (the D438 folder of `backend/services/<service>`, now `backend/<service>`), LAYOUT_PENDING, SHAPES_PENDING, ENTITY_LAYERS_PENDING, layout_pending(), shapes_pending(), layout_converted(); the globs of `backend/services/*/src` and `backend/services/*/tests` (now `backend/*/src` and `backend/*/tests`) left out of SOURCE_GLOBS and TEST_GLOBS.\n- BACKEND_NON_SERVICE_FOLDERS: FrozenSet[str] = frozenset({\"models\", \"shared\"}).\n- Kept with the same signatures: ROOT, BACKEND_FOLDER, SERVICE_MARKER, PACKAGE_GLOBS, SOURCE_GLOBS, TEST_GLOBS, SHARED_MODELS_SOURCE, SHARED_LIBRARY_SOURCE_GLOB, PLUGIN_AND_SDK_SOURCE_GLOBS, SHARED_MODELS_PACKAGE, ALLOWED_IMPORTS, CLOSED_SERVICES, OPEN_SERVICE_LAYERS, PYDANTIC_BASES, THIRD_PARTY_ATTRIBUTES, RUNNABLE_BASES, ROUTER_NAME, ROUTER_CLASS, DEPENDENCIES_FILE, METHOD_BANNERS, FRONTEND_FOLDER, NPM_SCOPE, FOLDER_LIMIT, FOLDER_LIMIT_IGNORES, SKIPPED_FOLDERS, service_folders(root: Path) -> List[Path] (only the folders backend/<name>/ holding a Dockerfile, models and shared and hidden or _ folders left out), service_source_folders(root: Path) -> List[Path], package_folders(root: Path) -> List[Path], source_folders(root: Path) -> List[Path], package_test_folders(root: Path) -> List[Path], distribution_name(package_folder: Path) -> Optional[str], closed_service(package_folder: Path) -> bool.\n- Added: FORCED_ANNOTATIONS: FrozenSet[str], the names of the functions whose signature Python or a third-party base forces to name Any or object, one per line with a comment naming who forces it.\n- Added: ENTITY_NAMED_FILES: Dict[str, str], each file of backend/, plugins/ or sdk/ named after an entity whose own name ends in _service, _repository, _store, _response or _request (D579), its path relative to the root (POSIX) to the entity's class name, exactly: {\"backend/devops/src/erp_devops/models/requests/bug_or_feature_request.py\": \"BugOrFeatureRequest\", \"backend/devops/tests/models/requests/test_bug_or_feature_request.py\": \"BugOrFeatureRequest\", \"backend/models/src/erp_models/testing/stand_in/stand_in_request.py\": \"StandInRequest\", \"backend/models/tests/testing/stand_in/test_stand_in_request.py\": \"StandInRequest\"}.\n- EntityLayerScanner (tests/conventions/entities/entity_layer_scanner.py) keeps its public methods and signatures and finds the entity files under their D579 names: service/<entity>/<entity>.py holds <Entity>Service and storage/<entity>/<entity>.py holds <Entity>Repository; a file still named <entity>_service.py or <entity>_repository.py is no entity file.\n- The shape, exception and shared-name scanners keep their public methods and signatures and judge every package, with no pending list.",
    "wave": 2
  },
  {
    "id": "K48",
    "title": "Rename the devops files named after their layer (D579), with move_modules.py",
    "agent": "implementer",
    "depends_on": [
      "K46"
    ],
    "files": [
      "backend/devops/src/erp_devops/",
      "backend/devops/tests/",
      "backend/devops/pyproject.toml",
      "docs/tickets/T1.44/tests-evidences/renames-devops.yaml"
    ],
    "brief": "Apply D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md) to the closed devops service (acceptance criteria 22 and 23 of docs/tickets/T1.44/TICKET.md). Every Python file of backend/devops whose name ends in _service, _repository, _store, _response or _request drops the suffix, and nothing else of its name changes. Each class keeps its name and its suffix. Each test file and each test folder named after a source file follows it.\n1. Write docs/tickets/T1.44/tests-evidences/renames-devops.yaml in the format of ModuleMovePlanReader (`moves:` then a list of `{from: <path>, to: <path>}`, paths relative to the root, folders allowed). It holds the table of the interface of this task, plus every other file of backend/devops that ends in one of the five suffixes when you start (T1.12's audit, rights and runs files once that ticket is done), named the same way.\n2. Run `python3 .claude/scripts/layout/move_modules.py docs/tickets/T1.44/tests-evidences/renames-devops.yaml --check`, then without --check. This is the T1.42 codemod: it moves the files and rewrites every import.\n3. Check with grep that no import, `tests.` helper import or string path of backend/devops still names an old module, and fix the ones the codemod missed inside backend/devops.\nRules:\n- The codemod may change a file outside backend/devops. Revert that change and list the file, with the rewrite it needs, in your result: the task that owns that folder applies it.\n- A file that would take a name already used in its folder must not get another name you choose, since D579 says the owner decides. The plan's answer for the three devops collisions is in the interface.\n- devops already runs pytest with --import-mode=importlib. Keep it in backend/devops/pyproject.toml, and change nothing else there.\n- Change no code beyond the imports and the paths.\n- Do not run move_modules.py on anything but this plan.\nThe class shapes of D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md) and the layout of D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) are left to K27 and K40.\n\nInterface (the tests and the code meet on it): Renames of backend/devops (D579), each a move of docs/tickets/T1.44/tests-evidences/renames-devops.yaml (`moves: [{from, to}]`), classes unchanged:\nsrc/erp_devops/service/configuration/configuration_service.py -> src/erp_devops/service/configuration/configuration.py (ConfigurationService)\nsrc/erp_devops/service/health/health_service.py -> src/erp_devops/service/health/health.py (HealthService)\nsrc/erp_devops/service/log/log_service.py -> src/erp_devops/service/log/log.py (LogService)\nsrc/erp_devops/service/request/request_service.py -> src/erp_devops/service/request/request.py (RequestService)\nsrc/erp_devops/service/ticket_draft/ticket_draft_service.py -> src/erp_devops/service/ticket_draft/ticket_draft.py (TicketDraftService)\nsrc/erp_devops/service/triage/triage_service.py -> src/erp_devops/service/triage/triage.py (TriageService)\nsrc/erp_devops/service/user_feature/user_feature_service.py -> src/erp_devops/service/user_feature/user_feature.py (UserFeatureService)\nsrc/erp_devops/service/user_ticket/user_ticket_service.py -> src/erp_devops/service/user_ticket/user_ticket.py (UserTicketService)\nsrc/erp_devops/storage/configuration/configuration_repository.py -> src/erp_devops/storage/configuration/configuration.py (ConfigurationRepository)\nsrc/erp_devops/storage/request/request_repository.py -> src/erp_devops/storage/request/request.py (RequestRepository)\nsrc/erp_devops/storage/user_ticket/user_ticket_repository.py -> src/erp_devops/storage/user_ticket/user_ticket.py (UserTicketRepository)\nsrc/erp_devops/storage/vulnerability/vulnerability_repository.py -> src/erp_devops/storage/vulnerability/vulnerability.py (VulnerabilityRepository)\nsrc/erp_devops/entities/base_service.py -> src/erp_devops/entities/services/base.py (BaseService; collision answer proposed to the owner)\nsrc/erp_devops/entities/base_repository.py -> src/erp_devops/entities/repositories/base.py (BaseRepository; same)\ntests/entities/test_base_service.py -> tests/entities/services/test_base.py\ntests/entities/sample_service.py -> tests/entities/services/sample.py\ntests/entities/test_base_repository.py -> tests/entities/repositories/test_base.py\ntests/entities/sample_repository.py -> tests/entities/repositories/sample.py\ntests/service/configuration/test_configuration_service.py -> tests/service/configuration/test_configuration.py\ntests/service/health/test_health_service.py -> tests/service/health/test_health.py\ntests/service/log/test_log_service.py -> tests/service/log/test_log.py\ntests/service/ticket_draft/test_ticket_draft_service.py -> tests/service/ticket_draft/test_ticket_draft.py\ntests/service/user_feature/test_user_feature_service.py -> tests/service/user_feature/test_user_feature.py\ntests/storage/configuration/test_configuration_repository.py -> tests/storage/configuration/test_configuration.py\ntests/service/request/request_service/ -> tests/service/request/request/ (its files named after request_service follow)\ntests/service/triage/triage_service/ -> tests/service/triage/triage/\ntests/service/user_ticket/user_ticket_service/ -> tests/service/user_ticket/user_ticket/\ntests/storage/request/request_repository/ -> tests/storage/request/request/\ntests/storage/user_ticket/user_ticket_repository/ -> tests/storage/user_ticket/user_ticket/\ntests/support/stand_in/stand_in_request.py -> tests/support/stand_in/stand_in.py\n(all paths under backend/devops/; kept: src/erp_devops/models/requests/bug_or_feature_request.py and tests/models/requests/test_bug_or_feature_request.py, listed in ENTITY_NAMED_FILES; every other suffixed file found at start follows the same rule.)\nDotted modules follow the paths: erp_devops.service.request.request_service -> erp_devops.service.request.request, erp_devops.entities.base_service -> erp_devops.entities.services.base, tests.service.request.request_service.<x> -> tests.service.request.request.<x>, and so on. Also, on top of the D579 renames (plan change asked by the person on 2026-12-01): every file and folder of backend/devops (src/ and tests/) whose name starts with `agent_`, the DevOps agents' runs, reads, writes and rights with their exceptions, routers, services and repositories, gets the prefix `devops_agent_` instead (e.g. `agent_run` → `devops_agent_run`, `agent_right` → `devops_agent_right`), and each test file or folder follows its source (`test_agent_*` → `test_devops_agent_*`). Rename with move_modules.py so every import follows, list each move in renames-devops.yaml, and keep the class names (D579 keeps them). After the renames, `git ls-files backend/devops | grep -E '(^|/)(test_)?agent_'` prints nothing.",
    "done_when": "`find backend/devops -name '*.py' | grep -E '_(service|repository|store|response|request)\\.py$'` prints only the two bug_or_feature_request files; `python3 .claude/scripts/layout/move_modules.py docs/tickets/T1.44/tests-evidences/renames-devops.yaml --check` exits 0; `uv run --package devops pytest backend/devops/tests -n 2` passes; `uv run mypy backend/devops/src` passes. `git ls-files -co --exclude-standard backend/devops | grep -E '(^|/)(test_)?agent_'` prints nothing.",
    "interface": "Renames of backend/devops (D579), each a move of docs/tickets/T1.44/tests-evidences/renames-devops.yaml (`moves: [{from, to}]`), classes unchanged:\nsrc/erp_devops/service/configuration/configuration_service.py -> src/erp_devops/service/configuration/configuration.py (ConfigurationService)\nsrc/erp_devops/service/health/health_service.py -> src/erp_devops/service/health/health.py (HealthService)\nsrc/erp_devops/service/log/log_service.py -> src/erp_devops/service/log/log.py (LogService)\nsrc/erp_devops/service/request/request_service.py -> src/erp_devops/service/request/request.py (RequestService)\nsrc/erp_devops/service/ticket_draft/ticket_draft_service.py -> src/erp_devops/service/ticket_draft/ticket_draft.py (TicketDraftService)\nsrc/erp_devops/service/triage/triage_service.py -> src/erp_devops/service/triage/triage.py (TriageService)\nsrc/erp_devops/service/user_feature/user_feature_service.py -> src/erp_devops/service/user_feature/user_feature.py (UserFeatureService)\nsrc/erp_devops/service/user_ticket/user_ticket_service.py -> src/erp_devops/service/user_ticket/user_ticket.py (UserTicketService)\nsrc/erp_devops/storage/configuration/configuration_repository.py -> src/erp_devops/storage/configuration/configuration.py (ConfigurationRepository)\nsrc/erp_devops/storage/request/request_repository.py -> src/erp_devops/storage/request/request.py (RequestRepository)\nsrc/erp_devops/storage/user_ticket/user_ticket_repository.py -> src/erp_devops/storage/user_ticket/user_ticket.py (UserTicketRepository)\nsrc/erp_devops/storage/vulnerability/vulnerability_repository.py -> src/erp_devops/storage/vulnerability/vulnerability.py (VulnerabilityRepository)\nsrc/erp_devops/entities/base_service.py -> src/erp_devops/entities/services/base.py (BaseService; collision answer proposed to the owner)\nsrc/erp_devops/entities/base_repository.py -> src/erp_devops/entities/repositories/base.py (BaseRepository; same)\ntests/entities/test_base_service.py -> tests/entities/services/test_base.py\ntests/entities/sample_service.py -> tests/entities/services/sample.py\ntests/entities/test_base_repository.py -> tests/entities/repositories/test_base.py\ntests/entities/sample_repository.py -> tests/entities/repositories/sample.py\ntests/service/configuration/test_configuration_service.py -> tests/service/configuration/test_configuration.py\ntests/service/health/test_health_service.py -> tests/service/health/test_health.py\ntests/service/log/test_log_service.py -> tests/service/log/test_log.py\ntests/service/ticket_draft/test_ticket_draft_service.py -> tests/service/ticket_draft/test_ticket_draft.py\ntests/service/user_feature/test_user_feature_service.py -> tests/service/user_feature/test_user_feature.py\ntests/storage/configuration/test_configuration_repository.py -> tests/storage/configuration/test_configuration.py\ntests/service/request/request_service/ -> tests/service/request/request/ (its files named after request_service follow)\ntests/service/triage/triage_service/ -> tests/service/triage/triage/\ntests/service/user_ticket/user_ticket_service/ -> tests/service/user_ticket/user_ticket/\ntests/storage/request/request_repository/ -> tests/storage/request/request/\ntests/storage/user_ticket/user_ticket_repository/ -> tests/storage/user_ticket/user_ticket/\ntests/support/stand_in/stand_in_request.py -> tests/support/stand_in/stand_in.py\n(all paths under backend/devops/; kept: src/erp_devops/models/requests/bug_or_feature_request.py and tests/models/requests/test_bug_or_feature_request.py, listed in ENTITY_NAMED_FILES; every other suffixed file found at start follows the same rule.)\nDotted modules follow the paths: erp_devops.service.request.request_service -> erp_devops.service.request.request, erp_devops.entities.base_service -> erp_devops.entities.services.base, tests.service.request.request_service.<x> -> tests.service.request.request.<x>, and so on.",
    "wave": 2
  },
  {
    "id": "K49",
    "title": "Rename the open product's files named after their layer (D579), with move_modules.py",
    "agent": "implementer",
    "depends_on": [
      "K46"
    ],
    "files": [
      "backend/platform/src/erp_platform/",
      "backend/platform/tests/",
      "backend/shared/config/src/",
      "backend/shared/config/tests/",
      "backend/shared/context/src/",
      "backend/shared/context/tests/",
      "backend/shared/country-rules/src/",
      "backend/shared/country-rules/tests/",
      "backend/shared/entities/src/",
      "backend/shared/entities/tests/",
      "backend/shared/entities/pyproject.toml",
      "backend/shared/country-rules/pyproject.toml",
      "backend/shared/lifecycle/src/",
      "backend/shared/lifecycle/tests/",
      "backend/shared/logging/src/",
      "backend/shared/logging/tests/",
      "backend/shared/metering/src/",
      "backend/shared/metering/tests/",
      "backend/shared/outbox/src/",
      "backend/shared/outbox/tests/",
      "backend/shared/testing/src/",
      "backend/shared/testing/tests/",
      "docs/tickets/T1.44/tests-evidences/renames-open.yaml"
    ],
    "brief": "Apply D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md) to the open product: backend/platform, backend/shared and backend/models (acceptance criteria 22 and 23 of docs/tickets/T1.44/TICKET.md). plugins/ and sdk/ hold no such file. Every Python file whose name ends in _service, _repository, _store, _response or _request drops the suffix, and nothing else of its name changes. Each class keeps its name and its suffix. Each test file and each test folder named after a source file follows it.\n1. Write docs/tickets/T1.44/tests-evidences/renames-open.yaml in the format of ModuleMovePlanReader (`moves:` then a list of `{from: <path>, to: <path>}`, paths relative to the root). It holds the table of the interface of this task, plus any other suffixed file of these packages found when you start, named the same way.\n2. Run `python3 .claude/scripts/layout/move_modules.py docs/tickets/T1.44/tests-evidences/renames-open.yaml --check`, then without --check. This is the T1.42 codemod: it moves the files and rewrites every import, across packages too (erp_entities' bases are imported by platform and the shared libraries).\n3. Check with grep that no import, `tests.` helper import or string path of these packages still names an old module.\nRules:\n- The codemod may change a file outside your folders. Revert that change and list the file, with the rewrite it needs, in your result for the task that owns it.\n- A file that would take a name already used in its folder (none is expected) must not get another name you choose: stop and report it, since D579 says the owner decides.\n- When two test files of one package end up with the same name (erp-entities: tests/service/test_base.py and tests/storage/test_base.py; erp-country-rules if tests/models/packs/test_country_pack.py still exists), set pytest's --import-mode=importlib in that package's pyproject.toml, as devops, platform and erp-context already do (D579).\n- Change no code beyond the imports and the paths.\nThe docstrings, typing and D578 shape (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md) are left to K34, K35, K37, K38 and K41. The layout is D576's (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md).\n\nInterface (the tests and the code meet on it): Renames of the open product (D579), each a move of docs/tickets/T1.44/tests-evidences/renames-open.yaml (`moves: [{from, to}]`), classes unchanged:\nbackend/shared/entities/src/erp_entities/service/base_service.py -> backend/shared/entities/src/erp_entities/service/base.py (BaseService)\nbackend/shared/entities/src/erp_entities/storage/base_repository.py -> backend/shared/entities/src/erp_entities/storage/base.py (BaseRepository)\nbackend/shared/entities/tests/service/test_base_service.py -> backend/shared/entities/tests/service/test_base.py\nbackend/shared/entities/tests/service/note_service.py -> backend/shared/entities/tests/service/note.py\nbackend/shared/entities/tests/service/settings_service.py -> backend/shared/entities/tests/service/settings.py\nbackend/shared/entities/tests/storage/test_base_repository.py -> backend/shared/entities/tests/storage/test_base.py\nbackend/shared/entities/tests/storage/note_repository.py -> backend/shared/entities/tests/storage/note.py\nbackend/shared/context/src/erp_context/api/problems/problem_response.py -> backend/shared/context/src/erp_context/api/problems/problem.py (ProblemResponse)\nbackend/shared/context/src/erp_context/service/context/company_context_service.py -> backend/shared/context/src/erp_context/service/context/company_context.py (CompanyContextService)\nbackend/shared/context/src/erp_context/service/rights/rights_service.py -> backend/shared/context/src/erp_context/service/rights/rights.py (RightsService)\nbackend/shared/context/src/erp_context/storage/context/request_context_store.py -> backend/shared/context/src/erp_context/storage/context/request_context.py (RequestContextStore)\nbackend/shared/context/tests/api/problems/test_problem_response.py -> backend/shared/context/tests/api/problems/test_problem.py\nbackend/shared/context/tests/service/context/test_company_context_service.py -> backend/shared/context/tests/service/context/test_company_context.py\nbackend/shared/context/tests/service/rights/test_rights_service.py -> backend/shared/context/tests/service/rights/test_rights.py\nbackend/shared/context/tests/storage/context/test_request_context_store.py -> backend/shared/context/tests/storage/context/test_request_context.py\nbackend/shared/country-rules/src/erp_country_rules/storage/packs/country_pack_repository.py -> backend/shared/country-rules/src/erp_country_rules/storage/packs/country_pack.py (CountryPackRepository)\nbackend/shared/country-rules/tests/storage/packs/test_country_pack_repository.py -> backend/shared/country-rules/tests/storage/packs/test_country_pack.py\nbackend/shared/metering/src/erp_metering/storage/servers/metering_server_repository.py -> backend/shared/metering/src/erp_metering/storage/servers/metering_server.py (MeteringServerRepository)\nbackend/shared/metering/tests/storage/servers/test_metering_server_repository.py -> backend/shared/metering/tests/storage/servers/test_metering_server.py\nbackend/shared/outbox/src/erp_outbox/storage/outbox_store.py -> backend/shared/outbox/src/erp_outbox/storage/outbox.py (OutboxStore)\nbackend/shared/outbox/src/erp_outbox/storage/sqlite/sqlite_outbox_store.py -> backend/shared/outbox/src/erp_outbox/storage/sqlite/sqlite_outbox.py (SqliteOutboxStore)\nbackend/shared/outbox/tests/storage/sqlite/test_sqlite_outbox_store.py -> backend/shared/outbox/tests/storage/sqlite/test_sqlite_outbox.py\nbackend/shared/outbox/tests/service/relay/unmarkable_store.py -> backend/shared/outbox/tests/service/relay/unmarkable.py\nbackend/platform/src/erp_platform/service/contracts/contract_service.py -> backend/platform/src/erp_platform/service/contracts/contract.py (ContractService)\nbackend/platform/src/erp_platform/service/health/health_service.py -> backend/platform/src/erp_platform/service/health/health.py (HealthService)\nbackend/platform/src/erp_platform/service/problems/problem_service.py -> backend/platform/src/erp_platform/service/problems/problem.py (ProblemService)\nbackend/platform/src/erp_platform/storage/catalogs/error_code_repository.py -> backend/platform/src/erp_platform/storage/catalogs/error_code.py (ErrorCodeRepository)\nbackend/platform/src/erp_platform/storage/contracts/open_api_document_repository.py -> backend/platform/src/erp_platform/storage/contracts/open_api_document.py (OpenApiDocumentRepository)\nbackend/platform/tests/service/contracts/contract_service/ -> backend/platform/tests/service/contracts/contract/ (test_contract_service.py inside -> test_contract.py)\nbackend/platform/tests/service/health/test_health_service.py -> backend/platform/tests/service/health/test_health.py\nbackend/platform/tests/service/problems/test_problem_service.py -> backend/platform/tests/service/problems/test_problem.py\nbackend/platform/tests/storage/catalogs/test_error_code_repository.py -> backend/platform/tests/storage/catalogs/test_error_code.py\nbackend/platform/tests/storage/contracts/test_open_api_document_repository.py -> backend/platform/tests/storage/contracts/test_open_api_document.py\nKept (ENTITY_NAMED_FILES): backend/models/src/erp_models/testing/stand_in/stand_in_request.py and backend/models/tests/testing/stand_in/test_stand_in_request.py.\nDotted modules follow the paths: erp_entities.service.base_service -> erp_entities.service.base, erp_entities.storage.base_repository -> erp_entities.storage.base, erp_outbox.storage.outbox_store -> erp_outbox.storage.outbox, erp_context.api.problems.problem_response -> erp_context.api.problems.problem, and so on.",
    "done_when": "`find backend/models backend/shared backend/platform plugins sdk -name '*.py' | grep -E '_(service|repository|store|response|request)\\.py$'` prints only the two stand_in_request files of backend/models; `python3 .claude/scripts/layout/move_modules.py docs/tickets/T1.44/tests-evidences/renames-open.yaml --check` exits 0; `uv run --package <name> pytest <folder>/tests -n 2` passes for platform, erp-context, erp-country-rules, erp-entities, erp-metering and erp-outbox; `uv run mypy backend/platform/src backend/shared/*/src` passes.",
    "interface": "Renames of the open product (D579), each a move of docs/tickets/T1.44/tests-evidences/renames-open.yaml (`moves: [{from, to}]`), classes unchanged:\nbackend/shared/entities/src/erp_entities/service/base_service.py -> backend/shared/entities/src/erp_entities/service/base.py (BaseService)\nbackend/shared/entities/src/erp_entities/storage/base_repository.py -> backend/shared/entities/src/erp_entities/storage/base.py (BaseRepository)\nbackend/shared/entities/tests/service/test_base_service.py -> backend/shared/entities/tests/service/test_base.py\nbackend/shared/entities/tests/service/note_service.py -> backend/shared/entities/tests/service/note.py\nbackend/shared/entities/tests/service/settings_service.py -> backend/shared/entities/tests/service/settings.py\nbackend/shared/entities/tests/storage/test_base_repository.py -> backend/shared/entities/tests/storage/test_base.py\nbackend/shared/entities/tests/storage/note_repository.py -> backend/shared/entities/tests/storage/note.py\nbackend/shared/context/src/erp_context/api/problems/problem_response.py -> backend/shared/context/src/erp_context/api/problems/problem.py (ProblemResponse)\nbackend/shared/context/src/erp_context/service/context/company_context_service.py -> backend/shared/context/src/erp_context/service/context/company_context.py (CompanyContextService)\nbackend/shared/context/src/erp_context/service/rights/rights_service.py -> backend/shared/context/src/erp_context/service/rights/rights.py (RightsService)\nbackend/shared/context/src/erp_context/storage/context/request_context_store.py -> backend/shared/context/src/erp_context/storage/context/request_context.py (RequestContextStore)\nbackend/shared/context/tests/api/problems/test_problem_response.py -> backend/shared/context/tests/api/problems/test_problem.py\nbackend/shared/context/tests/service/context/test_company_context_service.py -> backend/shared/context/tests/service/context/test_company_context.py\nbackend/shared/context/tests/service/rights/test_rights_service.py -> backend/shared/context/tests/service/rights/test_rights.py\nbackend/shared/context/tests/storage/context/test_request_context_store.py -> backend/shared/context/tests/storage/context/test_request_context.py\nbackend/shared/country-rules/src/erp_country_rules/storage/packs/country_pack_repository.py -> backend/shared/country-rules/src/erp_country_rules/storage/packs/country_pack.py (CountryPackRepository)\nbackend/shared/country-rules/tests/storage/packs/test_country_pack_repository.py -> backend/shared/country-rules/tests/storage/packs/test_country_pack.py\nbackend/shared/metering/src/erp_metering/storage/servers/metering_server_repository.py -> backend/shared/metering/src/erp_metering/storage/servers/metering_server.py (MeteringServerRepository)\nbackend/shared/metering/tests/storage/servers/test_metering_server_repository.py -> backend/shared/metering/tests/storage/servers/test_metering_server.py\nbackend/shared/outbox/src/erp_outbox/storage/outbox_store.py -> backend/shared/outbox/src/erp_outbox/storage/outbox.py (OutboxStore)\nbackend/shared/outbox/src/erp_outbox/storage/sqlite/sqlite_outbox_store.py -> backend/shared/outbox/src/erp_outbox/storage/sqlite/sqlite_outbox.py (SqliteOutboxStore)\nbackend/shared/outbox/tests/storage/sqlite/test_sqlite_outbox_store.py -> backend/shared/outbox/tests/storage/sqlite/test_sqlite_outbox.py\nbackend/shared/outbox/tests/service/relay/unmarkable_store.py -> backend/shared/outbox/tests/service/relay/unmarkable.py\nbackend/platform/src/erp_platform/service/contracts/contract_service.py -> backend/platform/src/erp_platform/service/contracts/contract.py (ContractService)\nbackend/platform/src/erp_platform/service/health/health_service.py -> backend/platform/src/erp_platform/service/health/health.py (HealthService)\nbackend/platform/src/erp_platform/service/problems/problem_service.py -> backend/platform/src/erp_platform/service/problems/problem.py (ProblemService)\nbackend/platform/src/erp_platform/storage/catalogs/error_code_repository.py -> backend/platform/src/erp_platform/storage/catalogs/error_code.py (ErrorCodeRepository)\nbackend/platform/src/erp_platform/storage/contracts/open_api_document_repository.py -> backend/platform/src/erp_platform/storage/contracts/open_api_document.py (OpenApiDocumentRepository)\nbackend/platform/tests/service/contracts/contract_service/ -> backend/platform/tests/service/contracts/contract/ (test_contract_service.py inside -> test_contract.py)\nbackend/platform/tests/service/health/test_health_service.py -> backend/platform/tests/service/health/test_health.py\nbackend/platform/tests/service/problems/test_problem_service.py -> backend/platform/tests/service/problems/test_problem.py\nbackend/platform/tests/storage/catalogs/test_error_code_repository.py -> backend/platform/tests/storage/catalogs/test_error_code.py\nbackend/platform/tests/storage/contracts/test_open_api_document_repository.py -> backend/platform/tests/storage/contracts/test_open_api_document.py\nKept (ENTITY_NAMED_FILES): backend/models/src/erp_models/testing/stand_in/stand_in_request.py and backend/models/tests/testing/stand_in/test_stand_in_request.py.\nDotted modules follow the paths: erp_entities.service.base_service -> erp_entities.service.base, erp_entities.storage.base_repository -> erp_entities.storage.base, erp_outbox.storage.outbox_store -> erp_outbox.storage.outbox, erp_context.api.problems.problem_response -> erp_context.api.problems.problem, and so on.",
    "wave": 2
  },
  {
    "id": "K51",
    "title": "Logger argument scanner",
    "agent": "implementer",
    "depends_on": [
      "K50"
    ],
    "files": [
      "tests/conventions/loggers/logger_argument_scanner.py"
    ],
    "interface": "Module tests/conventions/loggers/logger_argument_scanner.py (no base class):\n\nclass LoggerArgumentScanner:\n    ASSIGNMENT: ClassVar[str] = \"self.logger = logger if logger else getLogger(__name__)\"\n    ANNOTATION: ClassVar[str] = \"Optional[Logger]\"\n    def __init__(self, root: Path) -> None\n    def breaches(self) -> List[str]\n\n- It reads every Python file under src/ of the packages of backend/ (services, backend/shared/*, backend/models excluded since models never log), plugins/*/src and sdk/src, skipping any models/ package.\n- A class logs when its body reads self.logger. Each breach is one string \"<path>:<line> <Class>: <reason>\", sorted, for:\n  1. a logging class whose __init__ does not take logger as its LAST parameter;\n  2. a logger parameter not annotated exactly Optional[Logger] or whose default is not None;\n  3. an __init__ that neither assigns self.logger with exactly ASSIGNMENT nor passes logger as the last argument of super().__init__(...);\n  4. a logging class with no __init__ of its own that no scanned class subclasses (a base class with no __init__ is allowed only when every scanned subclass that logs satisfies 1 to 3).",
    "brief": "Ticket T1.44 (docs/tickets/T1.44/TICKET.md), plan change asked by the person on 2026-12-01. Implement the scanner the tests of K50 are written against, with the standard library only (ast), in the shape of the other scanners of tests/conventions/ (e.g. tests/conventions/endpoints/endpoint_scanner.py). Do not change any product file: the breaches it finds on the repository are fixed by K27, K37 and K38. Module tests/conventions/loggers/logger_argument_scanner.py (no base class):\n\nclass LoggerArgumentScanner:\n    ASSIGNMENT: ClassVar[str] = \"self.logger = logger if logger else getLogger(__name__)\"\n    ANNOTATION: ClassVar[str] = \"Optional[Logger]\"\n    def __init__(self, root: Path) -> None\n    def breaches(self) -> List[str]\n\n- It reads every Python file under src/ of the packages of backend/ (services, backend/shared/*, backend/models excluded since models never log), plugins/*/src and sdk/src, skipping any models/ package.\n- A class logs when its body reads self.logger. Each breach is one string \"<path>:<line> <Class>: <reason>\", sorted, for:\n  1. a logging class whose __init__ does not take logger as its LAST parameter;\n  2. a logger parameter not annotated exactly Optional[Logger] or whose default is not None;\n  3. an __init__ that neither assigns self.logger with exactly ASSIGNMENT nor passes logger as the last argument of super().__init__(...);\n  4. a logging class with no __init__ of its own that no scanned class subclasses (a base class with no __init__ is allowed only when every scanned subclass that logs satisfies 1 to 3).",
    "done_when": "`uv run pytest tests/conventions/loggers/test_logger_argument_scanner.py -n 2` passes and `uv run ruff check tests/conventions/loggers` passes.",
    "wave": 2
  },
  {
    "id": "K53",
    "title": "InternalHelperScanner",
    "agent": "implementer",
    "depends_on": [
      "K52"
    ],
    "files": [
      "tests/conventions/banners/internal_helper_scanner.py"
    ],
    "brief": "Plan change approved by the person on 2026-12-01 (criterion 28): every method under a class's \"Internal Helpers Methods\" banner starts with an underscore (`_collect`, never `collect`), as in backend/devops/src/erp_devops/service/masking/masker.py, which breaks it today. Implement the scanner the K52 tests drive, with ast (no regex on code), in the shape of tests/conventions/loggers/logger_argument_scanner.py: one class, ClassVars in UPPER_CASE, a Google docstring on the class and every method, no `|` unions, sync methods before async ones. Interface: Module tests/conventions/banners/internal_helper_scanner.py (no base class):\n\nclass InternalHelperScanner:\n    BANNER: ClassVar[str] = \"Internal Helpers Methods\"\n    PUBLIC_BANNER: ClassVar[str] = \"Publicly Exposed Methods\"\n    def __init__(self, root: Path) -> None\n    def breaches(self) -> List[str]\n\nbreaches() returns one 'path:line Class.method' per method (def or async def) declared after a class's 'Internal Helpers Methods' banner comment and before its 'Publicly Exposed Methods' banner (or the end of the class) whose name does not start with '_', sorted, for every Python file of backend/, plugins/, sdk/, tests/ and the harness (.claude/scripts, .claude/hooks, .claude/skills/*/scripts, .github/scripts), virtual environments and node_modules left out. A Pydantic validator (@field_validator, @model_validator) under that banner is a breach too: it is fixed by moving it above the banners, where AGENT.md's File shape puts validators, not by renaming it.",
    "done_when": "`uv run pytest tests/conventions/banners/test_internal_helper_scanner.py -n 2` passes; test_internal_helpers.py runs and lists the breaches that K27, K34, K37, K38, K40 and K41 then fix.",
    "interface": "Module tests/conventions/banners/internal_helper_scanner.py (no base class):\n\nclass InternalHelperScanner:\n    BANNER: ClassVar[str] = \"Internal Helpers Methods\"\n    PUBLIC_BANNER: ClassVar[str] = \"Publicly Exposed Methods\"\n    def __init__(self, root: Path) -> None\n    def breaches(self) -> List[str]\n\nbreaches() returns one 'path:line Class.method' per method (def or async def) declared after a class's 'Internal Helpers Methods' banner comment and before its 'Publicly Exposed Methods' banner (or the end of the class) whose name does not start with '_', sorted, for every Python file of backend/, plugins/, sdk/, tests/ and the harness (.claude/scripts, .claude/hooks, .claude/skills/*/scripts, .github/scripts), virtual environments and node_modules left out. A Pydantic validator (@field_validator, @model_validator) under that banner is a breach too: it is fixed by moving it above the banners, where AGENT.md's File shape puts validators, not by renaming it.",
    "wave": 2
  },
  {
    "id": "K69",
    "title": "DocstringCompletenessScanner: Args, Returns and Raises",
    "agent": "implementer",
    "depends_on": [
      "K68"
    ],
    "files": [
      "tests/conventions/docstrings/completeness/docstring_completeness_scanner.py"
    ],
    "brief": "Write DocstringCompletenessScanner to the interface of K68, reusing the file discovery of DocstringSectionScanner (tests/conventions/docstrings/docstring_section_scanner.py) rather than copying it. Follow AGENT.md like the other scanners of tests/conventions/. Do not fix the offenders: K27, K65, K66, K67, K37, K70, K71 and K72 do. (plan change approved by the person, 2026-12-02)",
    "done_when": "`uv run pytest tests/conventions/docstrings/completeness/test_docstring_completeness_scanner.py -n 2` passes; `uv run ruff check tests/conventions` and `uv run mypy` on the file pass.",
    "interface": "Module tests/conventions/docstrings/completeness/docstring_completeness_scanner.py:\n\nclass DocstringCompletenessScanner:\n    def __init__(self, root: Path) -> None\n    def incomplete_docstrings(self) -> List[str]",
    "wave": 2
  },
  {
    "id": "K17",
    "title": "Remove the old layout and the layout codemods from the harness",
    "agent": "implementer",
    "depends_on": [
      "K07",
      "K08",
      "K09",
      "K48",
      "K49"
    ],
    "files": [
      ".claude/scripts/erp_harness/layout/backend_layout.py",
      ".claude/scripts/erp_harness/layout/derived_files.py",
      ".claude/scripts/erp_harness/layout/model_importer_areas.py",
      ".claude/scripts/erp_harness/layout/ci_selection.py",
      ".claude/scripts/erp_harness/layout/paths/retired_lines.py",
      ".claude/scripts/erp_harness/layout/commands/__init__.py",
      ".claude/scripts/erp_harness/layout/commands/move_services_command.py",
      ".claude/scripts/erp_harness/layout/commands/move_modules_command.py",
      ".claude/scripts/erp_harness/layout/moves/",
      ".claude/scripts/erp_harness/layout/shapes/",
      ".claude/scripts/erp_harness/layout/models/",
      ".claude/scripts/layout/move_services.py",
      ".claude/scripts/layout/move_modules.py",
      ".claude/scripts/layout/shape_codemod.py",
      ".claude/rules/enforcement.json",
      ".claude/hooks/layer-checks.json"
    ],
    "brief": "Remove the support of the old layout and the layout codemods from the harness (acceptance criteria 2 and 6 of docs/tickets/T1.44/TICKET.md). The sources are D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consequences'), TKT-27, the single target tree of docs/technical/architecture/repository-layout.md, and D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md). D579 has the codemods removed only after the renames, which is why this task depends on K48 and K49.\n- BackendLayout reads the D576 layout only, to the interface of this task.\n- Delete the codemods of T1.37, T1.38 and T1.42: the modules and command files listed in the interface, and the layout/models/ package if nothing is left in it. First grep .claude/ and .github/ for every import of them, and stop with blocked_by if a module outside these files imports one.\n- Drop from .claude/rules/enforcement.json and .claude/hooks/layer-checks.json every entry naming the old services folder of `backend/services/<service>` (now `backend/<service>`) or a removed command.\n- Bring every remaining file of erp_harness/layout/ to the D576 docstring rule (only Google sections after the summary line, every detail under Notes:), except paths/repository_paths.py, which belongs to K22. Bring them to D577 too (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object annotation; use erp_harness.models.json_types.JsonTypes or a precise type.\n- Docstrings no longer describe both layouts.\n- A path of a product file renamed by K48 or K49 that these files name follows its new path (tables of docs/tickets/T1.44/tests-evidences/renames-*.yaml).\nFollow AGENT.md 'Harness code'.\n\nInterface (the tests and the code meet on it): .claude/scripts/erp_harness/layout/backend_layout.py:\n\nclass BackendLayout:\n    BACKEND: ClassVar[str] = \"backend\"\n    LIBRARY_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"models\", \"shared\"})\n    SERVICE_MARKER: ClassVar[str] = \"Dockerfile\"\n    MANIFEST: ClassVar[str] = \"pyproject.toml\"\n    PACKAGE_GLOBS: ClassVar[Tuple[str, ...]] = (\"backend/models\", \"backend/shared/*\", \"plugins/*\", \"sdk\")\n    SERVICE_AREA: ClassVar[str] = r\"backend/(?!(?:models|shared)(?![\\w-]))[\\w-]+(?!\\.\\w)\"\n    def __init__(self, root: Path, logger: Optional[Logger] = None) -> None\n    def is_service_folder(self, folder: str) -> bool        # True only for backend/<name>, <name> visible, no dot, not a library folder\n    def service_of(self, path: str) -> Optional[str]         # backend/<name> or None\n    def service_folders(self) -> List[str]                   # backend/<name> holding a Dockerfile, sorted\n    def package_folders(self) -> List[str]\n    def package_of(self, path: str) -> Optional[str]\n    def distributions(self) -> Dict[str, str]\n- The SERVICES ClassVar (the D438 folder of `backend/services/<service>`, now `backend/<service>`) is removed.\n- Removed modules: erp_harness/layout/commands/move_services_command.py, erp_harness/layout/commands/move_modules_command.py, the packages erp_harness/layout/moves/ and erp_harness/layout/shapes/, erp_harness/layout/models/service_move_report.py, erp_harness/layout/models/module_move.py, the exceptions se_service_move_error.py and se_module_move_*.py of erp_harness/layout/models/exceptions/, and the command files .claude/scripts/layout/move_services.py, move_modules.py and shape_codemod.py.\n- Unchanged: erp_harness/layout/derived_files.py, model_importer_areas.py, ci_selection.py and paths/ keep their public classes and signatures.",
    "done_when": "`uv run pytest tests/harness/layout tests/harness/check_touched tests/harness/checks tests/harness/tickets tests/harness/roadmap_gantt tests/layout -n 2` passes, one folder at a time; `python3 .claude/scripts/tickets/tickets.py check T1.44` runs; `grep -rn 'move_services\\|shape_codemod\\|move_modules' .claude/scripts .claude/hooks .claude/rules .github` prints nothing.",
    "interface": ".claude/scripts/erp_harness/layout/backend_layout.py:\n\nclass BackendLayout:\n    BACKEND: ClassVar[str] = \"backend\"\n    LIBRARY_FOLDERS: ClassVar[FrozenSet[str]] = frozenset({\"models\", \"shared\"})\n    SERVICE_MARKER: ClassVar[str] = \"Dockerfile\"\n    MANIFEST: ClassVar[str] = \"pyproject.toml\"\n    PACKAGE_GLOBS: ClassVar[Tuple[str, ...]] = (\"backend/models\", \"backend/shared/*\", \"plugins/*\", \"sdk\")\n    SERVICE_AREA: ClassVar[str] = r\"backend/(?!(?:models|shared)(?![\\w-]))[\\w-]+(?!\\.\\w)\"\n    def __init__(self, root: Path, logger: Optional[Logger] = None) -> None\n    def is_service_folder(self, folder: str) -> bool        # True only for backend/<name>, <name> visible, no dot, not a library folder\n    def service_of(self, path: str) -> Optional[str]         # backend/<name> or None\n    def service_folders(self) -> List[str]                   # backend/<name> holding a Dockerfile, sorted\n    def package_folders(self) -> List[str]\n    def package_of(self, path: str) -> Optional[str]\n    def distributions(self) -> Dict[str, str]\n- The SERVICES ClassVar (the D438 folder of `backend/services/<service>`, now `backend/<service>`) is removed.\n- Removed modules: erp_harness/layout/commands/move_services_command.py, erp_harness/layout/commands/move_modules_command.py, the packages erp_harness/layout/moves/ and erp_harness/layout/shapes/, erp_harness/layout/models/service_move_report.py, erp_harness/layout/models/module_move.py, the exceptions se_service_move_error.py and se_module_move_*.py of erp_harness/layout/models/exceptions/, and the command files .claude/scripts/layout/move_services.py, move_modules.py and shape_codemod.py.\n- Unchanged: erp_harness/layout/derived_files.py, model_importer_areas.py, ci_selection.py and paths/ keep their public classes and signatures.",
    "wave": 3
  },
  {
    "id": "K21",
    "title": "AnnotationScanner: no Any and no object in a type annotation",
    "agent": "implementer",
    "depends_on": [
      "K01",
      "K19"
    ],
    "files": [
      "tests/conventions/typing/annotation_scanner.py"
    ],
    "brief": "Write tests/conventions/typing/annotation_scanner.py to the interface of this task, so that tests/conventions/typing/test_annotation_scanner.py passes (acceptance criterion 11 of docs/tickets/T1.44/TICKET.md; D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md, 'Choice' and 'Consequences'). It reads FORCED_ANNOTATIONS from tests/conventions/helpers.py, which K19 adds. Take the shape of tests/conventions/typing/union_scanner.py and AGENT.md: one class, ClassVars, the banners, Google docstrings with only sections after the summary line, and no Any or object annotation of its own. Parse string annotations with ast.parse(mode=\"eval\"). With this file, tests/conventions/typing/ holds five Python files: add no other. test_annotations.py fails on the repository until the sweep tasks have replaced every use, which is expected.\n\nInterface (the tests and the code meet on it): Module tests/conventions/typing/annotation_scanner.py (no base class):\n\nclass AnnotationScanner:\n    BANNED: ClassVar[FrozenSet[str]] = frozenset({\"Any\", \"object\"})\n    def __init__(self, root: Path, forced: Optional[FrozenSet[str]] = None) -> None   # forced defaults to tests.conventions.helpers.FORCED_ANNOTATIONS\n    def any_or_object_annotations(self) -> List[str]\n\n- Reports every annotation that names Any or object: bare, dotted (typing.Any, builtins.object), inside a subscript (Dict[str, object]) or inside a string annotation (parsed), on a parameter, a return, or an annotated assignment (module, class, ClassVar, instance attribute, local variable).\n- Reads every .py file of the src and tests folders of every package (tests.conventions.helpers.package_folders(root)), of the repository's tests/ (root / \"tests\"), and every harness file (tests.conventions.harness.harness_files.HarnessFiles(root).all_files()); folders of tests.conventions.helpers.SKIPPED_FOLDERS left out.\n- A function whose name is in `forced` may name Any or object in its parameters and return.\n- Base classes (`class X(object)`) and values (`object()`, `isinstance(v, object)`) are never reported.\n- Returns one text per offender, \"<path relative to root>:<line> <annotation text>\", sorted; [] when clean. Nothing is raised.\n\ntests.conventions.helpers.FORCED_ANNOTATIONS: FrozenSet[str], the names of the functions whose signature Python or a third-party base class forces to name Any or object (for example \"__eq__\"), one per line with a comment naming who forces it.\n\nModule tests/conventions/typing/test_annotations.py: class TestAnnotations asserting AnnotationScanner(ROOT).any_or_object_annotations() == [].",
    "done_when": "`uv run pytest tests/conventions/typing/test_annotation_scanner.py -n 2` passes and `uv run ruff check tests/conventions/typing` passes.",
    "interface": "Module tests/conventions/typing/annotation_scanner.py (no base class):\n\nclass AnnotationScanner:\n    BANNED: ClassVar[FrozenSet[str]] = frozenset({\"Any\", \"object\"})\n    def __init__(self, root: Path, forced: Optional[FrozenSet[str]] = None) -> None   # forced defaults to tests.conventions.helpers.FORCED_ANNOTATIONS\n    def any_or_object_annotations(self) -> List[str]\n\n- Reports every annotation that names Any or object: bare, dotted (typing.Any, builtins.object), inside a subscript (Dict[str, object]) or inside a string annotation (parsed), on a parameter, a return, or an annotated assignment (module, class, ClassVar, instance attribute, local variable).\n- Reads every .py file of the src and tests folders of every package (tests.conventions.helpers.package_folders(root)), of the repository's tests/ (root / \"tests\"), and every harness file (tests.conventions.harness.harness_files.HarnessFiles(root).all_files()); folders of tests.conventions.helpers.SKIPPED_FOLDERS left out.\n- A function whose name is in `forced` may name Any or object in its parameters and return.\n- Base classes (`class X(object)`) and values (`object()`, `isinstance(v, object)`) are never reported.\n- Returns one text per offender, \"<path relative to root>:<line> <annotation text>\", sorted; [] when clean. Nothing is raised.\n\ntests.conventions.helpers.FORCED_ANNOTATIONS: FrozenSet[str], the names of the functions whose signature Python or a third-party base class forces to name Any or object (for example \"__eq__\"), one per line with a comment naming who forces it.\n\nModule tests/conventions/typing/test_annotations.py: class TestAnnotations asserting AnnotationScanner(ROOT).any_or_object_annotations() == [].",
    "wave": 3
  },
  {
    "id": "K47",
    "title": "LayerNameScanner: no product file named after its layer or kind",
    "agent": "implementer",
    "depends_on": [
      "K46",
      "K19"
    ],
    "files": [
      "tests/conventions/file_names/layer_name_scanner.py"
    ],
    "brief": "Write tests/conventions/file_names/layer_name_scanner.py to the interface of this task, so that tests/conventions/file_names/test_layer_name_scanner.py passes (acceptance criteria 21 and 22 of docs/tickets/T1.44/TICKET.md; D579, docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md, 'Consequences'). Read ENTITY_NAMED_FILES and package_folders from tests/conventions/helpers.py, which K19 brings to that shape. Take the shape of tests/conventions/entities/entity_layer_scanner.py: one class, ClassVar constants, the banners, Google docstrings with only sections after the summary line, no Any or object annotation, no | union. Compare paths in POSIX form relative to the root. test_layer_names.py must pass on the repository once the renames of K48 and K49 have landed. If it fails, list the offending files in your result for K48 (backend/devops) or K49 (the open product) rather than renaming anything.\n\nInterface (the tests and the code meet on it): Module tests/conventions/file_names/layer_name_scanner.py (no base class):\n\nclass LayerNameScanner:\n    SUFFIXES: ClassVar[Tuple[str, ...]] = (\"_service\", \"_repository\", \"_store\", \"_response\", \"_request\")\n    def __init__(self, root: Path, listed: Optional[Dict[str, str]] = None) -> None   # listed defaults to tests.conventions.helpers.ENTITY_NAMED_FILES\n    def layer_named_files(self) -> List[str]\n    def listed_paths_missing(self) -> List[str]\n\n- Reads every .py file under the src/ and tests/ folders of every package of tests.conventions.helpers.package_folders(root) (backend/models, backend/shared/<lib>, backend/<service>, plugins/<plugin>, sdk); folders of tests.conventions.helpers.SKIPPED_FOLDERS left out. The repository's tests/, qa/, .claude/ and .github/ are never read.\n- layer_named_files: each such file whose name without \".py\" ends in one of SUFFIXES and whose path relative to root (POSIX) is not a key of `listed`; one text per file, \"<path relative to root> ends in <suffix>\", sorted.\n- listed_paths_missing: each key of `listed` that names no file under root; one text per key, \"<path> (<entity>) names no file\", sorted.\n- Both return [] when clean. Nothing is raised.\n\ntests.conventions.helpers.ENTITY_NAMED_FILES: Dict[str, str], path relative to the root to the entity's class name, exactly: {\"backend/devops/src/erp_devops/models/requests/bug_or_feature_request.py\": \"BugOrFeatureRequest\", \"backend/devops/tests/models/requests/test_bug_or_feature_request.py\": \"BugOrFeatureRequest\", \"backend/models/src/erp_models/testing/stand_in/stand_in_request.py\": \"StandInRequest\", \"backend/models/tests/testing/stand_in/test_stand_in_request.py\": \"StandInRequest\"}.\n\nModule tests/conventions/file_names/test_layer_names.py: class TestLayerNames, parametrised over the two method names, asserting LayerNameScanner(ROOT).<rule>() == [] (ROOT from tests.conventions.helpers).",
    "done_when": "`uv run pytest tests/conventions/file_names -n 2` passes and `uv run ruff check tests/conventions/file_names` passes.",
    "interface": "Module tests/conventions/file_names/layer_name_scanner.py (no base class):\n\nclass LayerNameScanner:\n    SUFFIXES: ClassVar[Tuple[str, ...]] = (\"_service\", \"_repository\", \"_store\", \"_response\", \"_request\")\n    def __init__(self, root: Path, listed: Optional[Dict[str, str]] = None) -> None   # listed defaults to tests.conventions.helpers.ENTITY_NAMED_FILES\n    def layer_named_files(self) -> List[str]\n    def listed_paths_missing(self) -> List[str]\n\n- Reads every .py file under the src/ and tests/ folders of every package of tests.conventions.helpers.package_folders(root) (backend/models, backend/shared/<lib>, backend/<service>, plugins/<plugin>, sdk); folders of tests.conventions.helpers.SKIPPED_FOLDERS left out. The repository's tests/, qa/, .claude/ and .github/ are never read.\n- layer_named_files: each such file whose name without \".py\" ends in one of SUFFIXES and whose path relative to root (POSIX) is not a key of `listed`; one text per file, \"<path relative to root> ends in <suffix>\", sorted.\n- listed_paths_missing: each key of `listed` that names no file under root; one text per key, \"<path> (<entity>) names no file\", sorted.\n- Both return [] when clean. Nothing is raised.\n\ntests.conventions.helpers.ENTITY_NAMED_FILES: Dict[str, str], path relative to the root to the entity's class name, exactly: {\"backend/devops/src/erp_devops/models/requests/bug_or_feature_request.py\": \"BugOrFeatureRequest\", \"backend/devops/tests/models/requests/test_bug_or_feature_request.py\": \"BugOrFeatureRequest\", \"backend/models/src/erp_models/testing/stand_in/stand_in_request.py\": \"StandInRequest\", \"backend/models/tests/testing/stand_in/test_stand_in_request.py\": \"StandInRequest\"}.\n\nModule tests/conventions/file_names/test_layer_names.py: class TestLayerNames, parametrised over the two method names, asserting LayerNameScanner(ROOT).<rule>() == [] (ROOT from tests.conventions.helpers).",
    "wave": 3
  },
  {
    "id": "K56",
    "title": "The D580 scanners and the folders about no entity",
    "agent": "implementer",
    "depends_on": [
      "K55",
      "K19"
    ],
    "files": [
      "tests/conventions/entity_folders/entity_folder_scanner.py",
      "tests/conventions/front_ends/front_end_folder_scanner.py",
      "tests/conventions/helpers.py"
    ],
    "brief": "Write EntityFolderScanner and FrontEndFolderScanner to the interface of K55 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md), like the other scanners of tests/conventions/, and add NO_ENTITY_FOLDERS to tests/conventions/helpers.py: the folders about no entity that D580 names (the base classes of erp_models/base/, the error families of exceptions/errors/, lifecycle/runnables/, api/exception_handlers/, the test support of erp_testing), each with its reason, and nothing D580 does not name; a kind folder of erp_models is listed only when the owner says so (D580, Assumptions). Do not move files: K57 to K61 do. Leave the other lists of helpers.py as they are. (plan change approved by the person, 2026-12-02)",
    "done_when": "`uv run pytest tests/conventions/entity_folders/test_entity_folder_scanner.py tests/conventions/front_ends/test_front_end_folder_scanner.py -n 2` passes; `uv run ruff check tests/conventions` passes.",
    "interface": "Module tests/conventions/entity_folders/entity_folder_scanner.py:\n\nclass EntityFolderScanner:\n    def __init__(self, root: Path) -> None\n    def mixed_entity_folders(self) -> List[str]  # sorted \"<path of the file>: not of <entity>\"\n    def stale_no_entity_folders(self) -> List[str]  # sorted listed paths that name no folder\n\nModule tests/conventions/front_ends/front_end_folder_scanner.py:\n\nclass FrontEndFolderScanner:\n    def __init__(self, root: Path) -> None\n    def files_outside_entity_folders(self) -> List[str]  # sorted repo-relative paths\n    def duplicate_names(self) -> List[str]  # sorted \"<app>: <name>: <path>, <path>\"\n\ntests/conventions/helpers.py: NO_ENTITY_FOLDERS: Dict[str, str] (repo-relative folder path to the reason it is about no entity)",
    "wave": 3
  },
  {
    "id": "K20",
    "title": "Design pages: the service and repository layers, the repository layout, the back end and the data model",
    "agent": "doc-writer",
    "depends_on": [
      "K19",
      "K15",
      "K16",
      "K17",
      "K47",
      "K48",
      "K49"
    ],
    "files": [
      "docs/technical/architecture/service-and-repository-layers.md",
      "docs/technical/architecture/repository-layout.md",
      "docs/technical/architecture/backend.md",
      "docs/technical/data/data-model.md"
    ],
    "brief": "Bring the design pages up to date (acceptance criteria 20 and 24 of docs/tickets/T1.44/TICKET.md).\n(1) docs/technical/architecture/service-and-repository-layers.md, with D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md): the bases with no __init__. `_unsupported(operation)` logs at ERROR and returns SEOperationNotSupportedError, which the operation raises as `raise self._unsupported(\"<operation>\")`, in place of the raising `_not_supported`. Each edition has its own 405 handler: erp_context's for the open product, and devops's own copy (D388, docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md). The constructor takes the logger last. Repositories are injected and named after their entity. Notes: lists the commands and the unsupported operations. Each class has a parametrised test_unsupported_operations.py. Name the tests that enforce each trait (tests/conventions/entities/operations/ and tests/conventions/entities/wiring/, with their method names). The skips are ended: no LAYOUT_PENDING or ENTITY_LAYERS_PENDING, and every package is judged.\n(2) In docs/technical/architecture/repository-layout.md, state that the transition is over. One layout is read by the harness, CI and the start rule, and the layout codemods are removed. tests/conventions/ enforces the endpoint, docstring, typing (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md) and file-name rules.\n(3) In the four pages, every product file named after its layer follows D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md): service/<entity>/<entity>.py, storage/<entity>/<entity>.py, erp_entities/service/base.py and the other renames of docs/tickets/T1.44/tests-evidences/renames-devops.yaml and renames-open.yaml. Say that a file is named after its entity or action and that its class keeps its suffix, and name the exceptions listed in ENTITY_NAMED_FILES of tests/conventions/helpers.py.\nName the old services folder only as `backend/services/<service>` (now `backend/<service>`) on one line. Plain British English, no em dash.",
    "done_when": "`uv run pytest tests/layout/test_repository_paths.py -n 2` passes on these pages; `grep -nE '_not_supported|LAYOUT_PENDING|[a-z]_(service|repository|store)\\.py' docs/technical/architecture/service-and-repository-layers.md docs/technical/architecture/repository-layout.md docs/technical/architecture/backend.md docs/technical/data/data-model.md` prints only lines that say these are gone.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K22",
    "title": "The done tickets' document rewriter, and RepositoryPaths on docs/tickets/",
    "agent": "implementer",
    "depends_on": [
      "K11",
      "K17"
    ],
    "files": [
      ".claude/scripts/erp_harness/layout/paths/ticket_documents_rewriter.py",
      ".claude/scripts/erp_harness/layout/paths/repository_paths.py",
      ".claude/scripts/erp_harness/layout/commands/rewrite_ticket_documents_command.py",
      ".claude/scripts/layout/rewrite_ticket_documents.py"
    ],
    "brief": "Build the script that rewrites the documents of the done tickets, to the interface of this task, and extend RepositoryPaths to docs/tickets/ for retired paths (acceptance criteria 3, 4 and 23 of docs/tickets/T1.44/TICKET.md). The sources are D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consequences': T1.44 rewrites the documents of the done tickets, so that their check scripts still print nothing) and D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md: the renamed paths are moved paths). K17 leaves layout/commands/__init__.py as an empty package file: keep it so, and list the command in it only if the other command packages list theirs. Every TICKET.md, PLAN.md and other document of an open ticket, T1.44's own included, must keep passing. A line that states the move (`backend/services/<service>` and `backend/<service>` on one line) is no problem. Bring repository_paths.py to D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): its `Dict[str, object]` becomes erp_harness.models.json_types.JsonTypes.Object. Bring it to the D576 docstring rule too. Follow AGENT.md 'Harness code': a thin command file, HarnessCommand, no module docstring, logs on stderr.\n\nInterface (the tests and the code meet on it): Module .claude/scripts/erp_harness/layout/paths/ticket_documents_rewriter.py:\n\nclass TicketDocumentsRewriter:\n    TICKETS: ClassVar[str] = \"docs/tickets\"\n    SUFFIXES: ClassVar[Tuple[str, ...]] = (\".md\", \".json\", \".yaml\")\n    def __init__(self, root: Path, moves: Dict[str, str], logger: Optional[Logger] = None) -> None\n    def rewrite_text(self, text: str) -> str\n    def rewrite_ticket(self, ticket: str) -> List[str]\n- rewrite_text: each line through RetiredLines().rewrite_line (erp_harness.layout.paths.retired_lines; `backend/services/<service>` becomes `backend/<service>`), then each key of `moves` (an old file path or dotted module) replaced by its value, longest key first, only where the key is not followed by a letter, a digit, \"_\" or \"-\"; idempotent.\n- rewrite_ticket(\"T1.20\"): rewrites in place every file with a suffix of SUFFIXES under <root>/docs/tickets/T1.20/, returns the relative paths of the changed files, sorted. A missing ticket folder returns [].\n\nModule .claude/scripts/erp_harness/layout/commands/rewrite_ticket_documents_command.py:\n\nclass RewriteTicketDocumentsCommand(HarnessCommand):   # erp_harness.commands.harness_command\n    def handle(self, argv: List[str]) -> int\n- Usage: rewrite_ticket_documents.py --moves <yaml> --ticket <ID> [--ticket <ID> ...] [--root <root>] [--check]. The moves file is YAML with one mapping `moves:` of old path or dotted module to new one.\n- Prints each rewritten file and returns 0; with --check rewrites nothing, prints each file that would change, returns 1 when any would, else 0; an unreadable or malformed moves file prints a message to stderr and returns 2; a usage error returns 2 (argparse).\n\nCommand file .claude/scripts/layout/rewrite_ticket_documents.py: the block of AGENT.md 'Harness code', running RewriteTicketDocumentsCommand().main(sys.argv[1:]).\n\n.claude/scripts/erp_harness/layout/paths/repository_paths.py: RepositoryPaths keeps its constructor and public methods (scanned_files, link_problems, build_path_problems, retired_path_problems, problems); retired_path_problems() now reads docs/tickets/ too; link_problems() still leaves docs/tickets/ out.",
    "done_when": "`uv run pytest tests/harness/layout/paths tests/harness/layout/commands -n 2` passes; `uv run pytest tests/layout/test_repository_paths.py -n 2` passes but for test_the_repository_names_no_dead_path on the documents of the done tickets, which K36 rewrites.",
    "interface": "Module .claude/scripts/erp_harness/layout/paths/ticket_documents_rewriter.py:\n\nclass TicketDocumentsRewriter:\n    TICKETS: ClassVar[str] = \"docs/tickets\"\n    SUFFIXES: ClassVar[Tuple[str, ...]] = (\".md\", \".json\", \".yaml\")\n    def __init__(self, root: Path, moves: Dict[str, str], logger: Optional[Logger] = None) -> None\n    def rewrite_text(self, text: str) -> str\n    def rewrite_ticket(self, ticket: str) -> List[str]\n- rewrite_text: each line through RetiredLines().rewrite_line (erp_harness.layout.paths.retired_lines; `backend/services/<service>` becomes `backend/<service>`), then each key of `moves` (an old file path or dotted module) replaced by its value, longest key first, only where the key is not followed by a letter, a digit, \"_\" or \"-\"; idempotent.\n- rewrite_ticket(\"T1.20\"): rewrites in place every file with a suffix of SUFFIXES under <root>/docs/tickets/T1.20/, returns the relative paths of the changed files, sorted. A missing ticket folder returns [].\n\nModule .claude/scripts/erp_harness/layout/commands/rewrite_ticket_documents_command.py:\n\nclass RewriteTicketDocumentsCommand(HarnessCommand):   # erp_harness.commands.harness_command\n    def handle(self, argv: List[str]) -> int\n- Usage: rewrite_ticket_documents.py --moves <yaml> --ticket <ID> [--ticket <ID> ...] [--root <root>] [--check]. The moves file is YAML with one mapping `moves:` of old path or dotted module to new one.\n- Prints each rewritten file and returns 0; with --check rewrites nothing, prints each file that would change, returns 1 when any would, else 0; an unreadable or malformed moves file prints a message to stderr and returns 2; a usage error returns 2 (argparse).\n\nCommand file .claude/scripts/layout/rewrite_ticket_documents.py: the block of AGENT.md 'Harness code', running RewriteTicketDocumentsCommand().main(sys.argv[1:]).\n\n.claude/scripts/erp_harness/layout/paths/repository_paths.py: RepositoryPaths keeps its constructor and public methods (scanned_files, link_problems, build_path_problems, retired_path_problems, problems); retired_path_problems() now reads docs/tickets/ too; link_problems() still leaves docs/tickets/ out.",
    "wave": 4
  },
  {
    "id": "K23",
    "title": "AGENT.md and CLAUDE.md: docstrings, harness code, typing, the layers, file names, the layout pointer",
    "agent": "doc-writer",
    "depends_on": [
      "K19",
      "K14",
      "K13",
      "K21",
      "K15",
      "K16",
      "K47",
      "K51",
      "K53"
    ],
    "files": [
      "AGENT.md",
      "CLAUDE.md"
    ],
    "brief": "Update AGENT.md and CLAUDE.md to the rules this ticket enforces (acceptance criteria 7, 10, 11, 20 and 24 of docs/tickets/T1.44/TICKET.md). AGENT.md:\n- 'Docstrings and comments': the summary line is followed only by Google sections (Attributes:, Args:, Returns:, Yields:, Raises:, Notes:), and every other detail sits under Notes:. An endpoint's docstring is its OpenAPI description, a line \\f, then its sections, and no other docstring holds \\f. Every endpoint is an async def (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md).\n- 'Harness code': the same docstring rule, with what a file does under its class's Notes:.\n- 'Typing' (D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): drop the sentence that allows object. No Any and no object in any annotation of any Python file, the harness's included. Use JsonValue, precise models, generics, a Protocol or a Union, and in the harness JsonTypes.Value and JsonTypes.Object of erp_harness.models.json_types and erp_ci.models.json_types. The forced signatures are listed by name in FORCED_ANNOTATIONS of tests/conventions/helpers.py.\n- The service and repository layers (D578, docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md): the five async operations; get in a service, read in a repository; `_unsupported`, which returns the error, and the `raise self._unsupported(\"<operation>\")` body; the logger last; repositories injected and named after their entity; Notes: listing the commands and the unsupported operations; a parametrised test_unsupported_operations.py; each edition's own 405 handler.\n- 'File shape' (D579, docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md): replace \"Each class has its own file, named after the class: `CustomerService` in `customer_service.py`.\" with \"Each class has its own file, named after the entity or action it is about, never after its layer or kind: `CustomerService` in `service/customers/customer.py`.\" Make every example follow: `from service.customers.customer import CustomerService`, `tests/service/customers/customer/`, `from tests.service.customers.customer.helpers import a_customer`.\n- 'Rules a test enforces': add the twelve new rules. One of them is the bullet \"A Python file of `backend/`, `plugins/` or `sdk/` whose name ends in `_service`, `_repository`, `_store`, `_response` or `_request`, but for the files listed in `tests/conventions/helpers.py`, named after an entity whose own name ends in that word. See [File shape](#file-shape).\" Remove every mention of LAYOUT_PENDING and of a transition list.\nCLAUDE.md: a pointer to the layout (D576, and AGENT.md 'Layout' and 'Mono-repo'), now that the transition is over.\nName the old services folder only as `backend/services/<service>` (now `backend/<service>`) on one line. Plain British English, no em dash. Also add to AGENT.md 'Rules a test enforces' the bullet: \"A class outside `src/models/` that logs and does not take `logger: Optional[Logger] = None` as its last constructor argument, set with `self.logger = logger if logger else getLogger(__name__)` or passed last to `super().__init__`. See [Logging](#logging).\" (tests/conventions/loggers/, plan change asked by the person on 2026-12-01). Also (criterion 28): in AGENT.md's File shape, state that every method under the \"Internal Helpers Methods\" banner starts with an underscore, and add to Rules a test enforces the bullet \"A method under a class's Internal Helpers Methods banner whose name does not start with an underscore\" (tests/conventions/banners/).",
    "done_when": "`uv run pytest tests/layout/test_repository_paths.py -n 2` passes on AGENT.md and CLAUDE.md; `grep -n 'LAYOUT_PENDING\\|truly opaque\\|customer_service' AGENT.md` prints nothing; `grep -n 'named after the entity or action it is about' AGENT.md` prints the File shape line; the Typing, Docstrings and comments, Harness code, File shape and Rules a test enforces sections state the rules above.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K24",
    "title": "Remove the old layout from CI's change detection and Bruno collections",
    "agent": "implementer",
    "depends_on": [
      "K02",
      "K18",
      "K13",
      "K21"
    ],
    "files": [
      ".github/scripts/erp_ci/changes/",
      ".github/scripts/erp_ci/api/"
    ],
    "brief": "The CI reads the D576 layout only (acceptance criterion 2 of docs/tickets/T1.44/TICKET.md; D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consequences'; TKT-27). Make the tests of K02 pass to the interface of this task. Drop the SERVICES ClassVar and every branch that reads the old services folder of `backend/services/<service>` (now `backend/<service>`). In the same folders, bring every docstring to the D576 rule (only Google sections after the summary line, details under Notes:) and every annotation to D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object, using erp_ci.models.json_types.JsonTypes. A forced signature missing from FORCED_ANNOTATIONS goes in your result for K19's owner. A path of a product file renamed by D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; tables of K48 and K49) follows its new path. Follow AGENT.md 'Harness code'.\n\nInterface (the tests and the code meet on it): .github/scripts/erp_ci/changes/change_discovery.py: its class keeps every public method and signature; it reads only the D576 layout: a service is a folder backend/<name>/ holding a Dockerfile (or the manifest the method reads), models and shared and hidden or _ folders left out; the SERVICES ClassVar (the D438 folder of `backend/services/<service>`, now `backend/<service>`) is removed.\n.github/scripts/erp_ci/changes/models/change_selection.py, .github/scripts/erp_ci/changes/commands/detect_changes_command.py: same fields and usage, services named backend/<name> only.\n.github/scripts/erp_ci/api/bruno_renderer.py and .github/scripts/erp_ci/api/commands/bruno_collection_command.py: --service backend/<name> only; usage text names backend/<name>.",
    "done_when": "`uv run pytest tests/ci/detect_changes tests/ci/bruno_collection tests/ci/export_openapi -n 2` passes; `uv run pytest tests/conventions/docstrings/test_docstring_sections.py tests/conventions/typing/test_annotations.py -n 2` lists no offender under .github/scripts/erp_ci/changes/ or .github/scripts/erp_ci/api/.",
    "interface": ".github/scripts/erp_ci/changes/change_discovery.py: its class keeps every public method and signature; it reads only the D576 layout: a service is a folder backend/<name>/ holding a Dockerfile (or the manifest the method reads), models and shared and hidden or _ folders left out; the SERVICES ClassVar (the D438 folder of `backend/services/<service>`, now `backend/<service>`) is removed.\n.github/scripts/erp_ci/changes/models/change_selection.py, .github/scripts/erp_ci/changes/commands/detect_changes_command.py: same fields and usage, services named backend/<name> only.\n.github/scripts/erp_ci/api/bruno_renderer.py and .github/scripts/erp_ci/api/commands/bruno_collection_command.py: --service backend/<name> only; usage text names backend/<name>.",
    "wave": 4
  },
  {
    "id": "K25",
    "title": "CI docstrings and typing: agents, commands, contracts, feature_study, github, pulls, releases, repository",
    "agent": "implementer",
    "depends_on": [
      "K18",
      "K13",
      "K21",
      "K14"
    ],
    "files": [
      ".github/scripts/erp_ci/__init__.py",
      ".github/scripts/erp_ci/agents/",
      ".github/scripts/erp_ci/commands/",
      ".github/scripts/erp_ci/contracts/",
      ".github/scripts/erp_ci/feature_study/",
      ".github/scripts/erp_ci/github/",
      ".github/scripts/erp_ci/pulls/",
      ".github/scripts/erp_ci/releases/",
      ".github/scripts/erp_ci/repository/"
    ],
    "brief": "Bring the listed folders of erp_ci to the rules this ticket adds (acceptance criteria 9, 10 and 11 of docs/tickets/T1.44/TICKET.md). The D576 docstring rule (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'): only Google sections after the summary line, every other detail under Notes:, no \\f. D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object in an annotation, replaced by erp_ci.models.json_types.JsonTypes.Value or JsonTypes.Object, a precise dataclass, a generic or a Protocol. A signature that Python or a third-party base forces, and that is missing from FORCED_ANNOTATIONS of tests/conventions/helpers.py, goes in your result for K19's owner. Never work around it. A path of a product file renamed by D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; tables of K48 and K49) that these files name follows its new path. Change no behaviour, no printed output and no public name. Follow AGENT.md 'Harness code'. Interface: No new module. K25 edits existing modules of .github/scripts/erp_ci/ (agents, commands, contracts, feature_study, github, pulls, releases, repository) for docstrings and D577 typing, with no change to any public name or signature beyond its annotations. .github/scripts/erp_ci/__init__.py already exists (empty, tracked) and stays empty. It uses erp_ci.models.json_types.JsonTypes (Value, Object), created by K18.",
    "done_when": "`uv run pytest tests/conventions/docstrings/test_docstring_sections.py tests/conventions/typing/test_annotations.py -n 2` lists no offender under the listed folders; `uv run pytest tests/ci/agent_run_report tests/ci/agents_token tests/ci/approval_guard tests/ci/release tests/ci/rulesets tests/ci/feature_study -n 2` passes, one folder at a time; `uv run ruff check .github/scripts` passes.",
    "interface": "No new module. K25 edits existing modules of .github/scripts/erp_ci/ (agents, commands, contracts, feature_study, github, pulls, releases, repository) for docstrings and D577 typing, with no change to any public name or signature beyond its annotations. .github/scripts/erp_ci/__init__.py already exists (empty, tracked) and stays empty. It uses erp_ci.models.json_types.JsonTypes (Value, Object), created by K18.",
    "wave": 4
  },
  {
    "id": "K26",
    "title": "CI docstrings and typing: runs, spec_checks, specs, triage",
    "agent": "implementer",
    "depends_on": [
      "K18",
      "K13",
      "K21",
      "K14"
    ],
    "files": [
      ".github/scripts/erp_ci/runs/",
      ".github/scripts/erp_ci/spec_checks/",
      ".github/scripts/erp_ci/specs/",
      ".github/scripts/erp_ci/triage/"
    ],
    "brief": "Bring the listed folders of erp_ci to the rules this ticket adds (acceptance criteria 9, 10 and 11 of docs/tickets/T1.44/TICKET.md). The D576 docstring rule (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'): only Google sections after the summary line, every other detail under Notes:, no \\f. D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object in an annotation, replaced by erp_ci.models.json_types.JsonTypes.Value or JsonTypes.Object, a precise dataclass, a generic or a Protocol. A forced signature missing from FORCED_ANNOTATIONS of tests/conventions/helpers.py goes in your result for K19's owner. A path of a product file renamed by D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; tables of K48 and K49) follows its new path. Change no behaviour, no printed output and no public name. Follow AGENT.md 'Harness code'.",
    "done_when": "`uv run pytest tests/conventions/docstrings/test_docstring_sections.py tests/conventions/typing/test_annotations.py -n 2` lists no offender under the listed folders; `uv run pytest tests/ci/resume_run tests/ci/spec_checks tests/ci/specs_feature tests/ci/spec_pull_request tests/ci/triage -n 2` passes, one folder at a time; `uv run ruff check .github/scripts` passes.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K27",
    "title": "devops api: endpoints, docstrings and typing",
    "agent": "implementer",
    "depends_on": [
      "K19",
      "K14",
      "K13",
      "K21",
      "K15",
      "K16",
      "K48",
      "K51",
      "K53",
      "K69"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/",
      "backend/devops/src/erp_devops/__init__.py",
      "backend/devops/tests/api/v1/copies/conftest.py",
      "backend/devops/tests/api/test_app_lifespan.py",
      "backend/devops/tests/api/openapi_before.json"
    ],
    "brief": "K27 is split in four by layer (plan change approved by the person, 2026-12-02): this task keeps erp_devops/api/ and the package root; K65 takes service/, K66 storage/, entities/ and lifecycle/, K67 models/. A finding in another layer goes in your result for its owner. Leave the closed devops service passing every new rule of tests/conventions/ (acceptance criteria 8 to 19 of docs/tickets/T1.44/TICKET.md), on the files K48 renamed.\n- D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'): every endpoint of api/ is an async def, and its docstring is the OpenAPI description, a line \\f, then Google sections. No \\f elsewhere. In every docstring, only Google sections follow the summary line.\n- D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object annotation. For example, the body of UserTicketRepository._post(self, path: str, body: Dict[str, object]) becomes pydantic's JsonValue or a precise model. devops imports no erp_models (D388, docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md, the AGPL boundary).\n- D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md): five async operations; get in a service and read in a repository; `_unsupported` returning the error, and `raise self._unsupported(\"<operation>\")` bodies; the logger last; repositories injected and named after their entity; Notes: listing the commands and the unsupported operations. Its bases of erp_devops/entities/ have no __init__.\nT1.40 built most of it, so change only what the scanners report, and keep the behaviour and the OpenAPI document (tests/api/test_openapi.py). K40 writes the missing test_unsupported_operations.py files: list them in your result for it. Do not rename any file.\n\nInterface (the tests and the code meet on it): No new module. The services of erp_devops/service/<entity>/<entity>.py and the repositories of erp_devops/storage/<entity>/<entity>.py (D579 names, after K48) keep their public class names and take the D578 shape: BaseService[ResourceT, KeyT, CreateT, ChangeT, QueryT] of erp_devops/entities/services/base.py and BaseRepository[RecordT, KeyT, CreateT, ChangeT, QueryT] of erp_devops/entities/repositories/base.py (no __init__, `_unsupported(self, operation: str) -> SEOperationNotSupportedError`), async create/get/update/delete/list (service) and create/read/update/delete/list (repository), `__init__(..., logger: Optional[Logger] = None)`, each repository an `Optional[<X>Repository] = None` parameter. Endpoints: `async def` with docstring description, `\\f`, Google sections. Also make every class of the files you own follow AGENT.md 'Logging' as tests/conventions/loggers/test_logger_arguments.py checks it (plan change asked by the person on 2026-12-01): a class outside models that logs takes `logger: Optional[Logger] = None` as its LAST constructor argument and sets `self.logger = logger if logger else getLogger(__name__)` (import Logger and getLogger from logging), or passes logger last to super().__init__; known today: erp_logging's ContextFilter (written with logging.Logger and logging.getLogger), and any breach T1.12 or T1.43 leave behind. `uv run pytest tests/conventions/loggers -n 2` must pass for your files. Also (plan change approved by the person on 2026-12-01, criterion 27, no redundancy): T1.12 left the runs router building its own application/problem+json answers through `RunProblemBuilder` (api/v1/runs/run_problem_builder.py, renamed by K48), beside devops' `ProblemHandler` family (api/exception_handlers/), which answers from the error catalogue. Fold it in: the runs router raises its errors and lets the registered `ProblemHandler` answer them, each with a code added to devops' error catalogue (conf/catalogs/), keeping the fields at fault in the answer as the handler's body allows; delete `RunProblemBuilder` and its module, and leave no other hand-built problem+json body under backend/devops/src. Also (criterion 28, plan change approved by the person on 2026-12-01): rename every method under an \"Internal Helpers Methods\" banner of backend/devops/src/erp_devops (e.g. Masker.collect, collect_texts, mask_text, mask_node, mask_with in service/masking/masker.py, YamlCatalog.read_mapping) so that it starts with an underscore, and every caller with it (move a Pydantic validator above the banners instead of renaming it); `uv run pytest tests/conventions/banners -n 2` lists no breach under your files. Every docstring also lists each parameter but self and cls under Args:, has Returns: (or Yields:) when the function returns a value, and Raises: when its own body raises (AGENT.md 'Docstrings and comments', enforced by DocstringCompletenessScanner of K69: `uv run pytest tests/conventions/docstrings/completeness -n 2`). Also (plan change approved by the person on 2026-12-02, after wave 4): you own the three api tests your changes break, and fix them: the `client` fixture of backend/devops/tests/api/v1/copies/conftest.py registers devops' problem handler before include_router, as the application factory does, so the copies routes answer 404, 409 and 422 again; backend/devops/tests/api/test_app_lifespan.py passes the logger by keyword, now that it is the last argument; and backend/devops/tests/api/openapi_before.json takes the three descriptions that changed (POST /v1/copies, GET /v1/copies/{run_id}, GET /v1/copies/{run_id}/mcp-config), regenerated from app.openapi() with json.dumps(..., sort_keys=True, indent=2), every other part unchanged.",
    "done_when": "`uv run pytest tests/conventions -n 2` lists no offender under backend/devops/src/erp_devops/api/, but a missing unsupported-operations test; `uv run --package devops pytest backend/devops/tests -n 2` passes; `uv run mypy backend/devops/src` and `uv run ruff check backend/devops` pass. `grep -rn 'RunProblemBuilder\\|run_problem_builder' backend/devops` prints nothing, and `grep -rln 'application/problem+json' backend/devops/src` lists only api/exception_handlers/.",
    "interface": "No new module. The services of erp_devops/service/<entity>/<entity>.py and the repositories of erp_devops/storage/<entity>/<entity>.py (D579 names, after K48) keep their public class names and take the D578 shape: BaseService[ResourceT, KeyT, CreateT, ChangeT, QueryT] of erp_devops/entities/services/base.py and BaseRepository[RecordT, KeyT, CreateT, ChangeT, QueryT] of erp_devops/entities/repositories/base.py (no __init__, `_unsupported(self, operation: str) -> SEOperationNotSupportedError`), async create/get/update/delete/list (service) and create/read/update/delete/list (repository), `__init__(..., logger: Optional[Logger] = None)`, each repository an `Optional[<X>Repository] = None` parameter. Endpoints: `async def` with docstring description, `\\f`, Google sections.",
    "wave": 4
  },
  {
    "id": "K28",
    "title": "Harness docstrings and typing: commands, contracts, markdown, plans, specs, docs",
    "agent": "implementer",
    "depends_on": [
      "K18",
      "K13",
      "K21",
      "K14"
    ],
    "files": [
      ".claude/scripts/erp_harness/__init__.py",
      ".claude/scripts/erp_harness/commands/",
      ".claude/scripts/erp_harness/contracts/",
      ".claude/scripts/erp_harness/markdown/",
      ".claude/scripts/erp_harness/plans/",
      ".claude/scripts/erp_harness/specs/",
      ".claude/scripts/erp_harness/docs/"
    ],
    "brief": "Rewrite the harness docstrings and typing of the listed folders of erp_harness (acceptance criteria 10 and 11 of docs/tickets/T1.44/TICKET.md). The D576 docstring rule (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'): only Google sections after the summary line, every other detail under Notes:, no \\f. D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object in an annotation, replaced by erp_harness.models.json_types.JsonTypes.Value or JsonTypes.Object, a precise dataclass, a generic or a Protocol. A forced signature missing from FORCED_ANNOTATIONS of tests/conventions/helpers.py goes in your result for K19's owner. A path of a product file renamed by D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; tables of K48 and K49) that these files name follows its new path. Change no behaviour, no printed output and no public name. Follow AGENT.md 'Harness code' (TKT-33). Interface: No new module. K28 edits existing modules of .claude/scripts/erp_harness/ (commands, contracts, markdown, plans, specs, docs) for docstrings and D577 typing, with no change to any public name or signature beyond its annotations. .claude/scripts/erp_harness/__init__.py already exists (empty, tracked) and stays empty. It uses erp_harness.models.json_types.JsonTypes (Value, Object), created by K18.",
    "done_when": "`uv run pytest tests/conventions/docstrings/test_docstring_sections.py tests/conventions/typing/test_annotations.py tests/conventions/endpoints/test_endpoints.py -n 2` lists no offender under the listed folders; `uv run pytest tests/harness/plan tests/harness/check_plan tests/harness/work_contract tests/conventions/harness -n 2` passes, one folder at a time; `uv run ruff check .claude/scripts` passes.",
    "interface": "No new module. K28 edits existing modules of .claude/scripts/erp_harness/ (commands, contracts, markdown, plans, specs, docs) for docstrings and D577 typing, with no change to any public name or signature beyond its annotations. .claude/scripts/erp_harness/__init__.py already exists (empty, tracked) and stays empty. It uses erp_harness.models.json_types.JsonTypes (Value, Object), created by K18.",
    "wave": 4
  },
  {
    "id": "K29",
    "title": "Harness docstrings and typing: github, hooks",
    "agent": "implementer",
    "depends_on": [
      "K18",
      "K13",
      "K21",
      "K14"
    ],
    "files": [
      ".claude/scripts/erp_harness/github/",
      ".claude/scripts/erp_harness/hooks/"
    ],
    "brief": "Rewrite the harness docstrings and typing of erp_harness/github/ and erp_harness/hooks/ (acceptance criteria 10 and 11 of docs/tickets/T1.44/TICKET.md). The D576 docstring rule (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'): only Google sections after the summary line, every other detail under Notes:, no \\f. D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object in an annotation; use erp_harness.models.json_types.JsonTypes or precise types. A forced signature missing from FORCED_ANNOTATIONS of tests/conventions/helpers.py goes in your result for K19's owner. A renamed product path (D579, docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; tables of K48 and K49) follows its new path. Change no behaviour, no hook message and no public name. Follow AGENT.md 'Harness code' (TKT-33).",
    "done_when": "`uv run pytest tests/conventions/docstrings/test_docstring_sections.py tests/conventions/typing/test_annotations.py -n 2` lists no offender under the two folders; `uv run pytest tests/harness/board tests/harness/gitflow tests/harness/guard_role tests/harness/guard_ownership tests/harness/check_touched tests/harness/format_edited -n 2` passes, one folder at a time; `uv run ruff check .claude/scripts` passes.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K30",
    "title": "Harness docstrings and typing: repair, team",
    "agent": "implementer",
    "depends_on": [
      "K18",
      "K13",
      "K21",
      "K14"
    ],
    "files": [
      ".claude/scripts/erp_harness/repair/",
      ".claude/scripts/erp_harness/team/"
    ],
    "brief": "Rewrite the harness docstrings and typing of erp_harness/repair/ and erp_harness/team/ (acceptance criteria 10 and 11 of docs/tickets/T1.44/TICKET.md). The D576 docstring rule (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'): only Google sections after the summary line, every other detail under Notes:, no \\f. D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object in an annotation; use erp_harness.models.json_types.JsonTypes or precise types. A forced signature missing from FORCED_ANNOTATIONS goes in your result for K19's owner. A renamed product path (D579, docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; tables of K48 and K49) follows its new path. Change no behaviour and no public name. Follow AGENT.md 'Harness code' (TKT-33).",
    "done_when": "`uv run pytest tests/conventions/docstrings/test_docstring_sections.py tests/conventions/typing/test_annotations.py -n 2` lists no offender under the two folders; `uv run pytest tests/harness/repair tests/harness/worker_handoff tests/harness/worker_handoff_evidence tests/harness/worker_record -n 2` passes, one folder at a time; `uv run ruff check .claude/scripts` passes.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K31",
    "title": "Harness docstrings and typing: reports",
    "agent": "implementer",
    "depends_on": [
      "K18",
      "K13",
      "K21",
      "K14"
    ],
    "files": [
      ".claude/scripts/erp_harness/reports/"
    ],
    "brief": "Rewrite the harness docstrings and typing of erp_harness/reports/ (acceptance criteria 10 and 11 of docs/tickets/T1.44/TICKET.md). The D576 docstring rule (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'): only Google sections after the summary line, every other detail under Notes:, no \\f. D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object in an annotation; use erp_harness.models.json_types.JsonTypes or precise types. A forced signature missing from FORCED_ANNOTATIONS goes in your result for K19's owner. A renamed product path (D579, docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; tables of K48 and K49) follows its new path. Change no behaviour, no report text and no public name. Follow AGENT.md 'Harness code' (TKT-33).",
    "done_when": "`uv run pytest tests/conventions/docstrings/test_docstring_sections.py tests/conventions/typing/test_annotations.py -n 2` lists no offender under .claude/scripts/erp_harness/reports/; `uv run pytest tests/harness/roadmap_gantt tests/harness/progress tests/harness/efficiency -n 2` passes, one folder at a time; `uv run ruff check .claude/scripts` passes.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K32",
    "title": "Harness docstrings and typing: tickets",
    "agent": "implementer",
    "depends_on": [
      "K18",
      "K13",
      "K21",
      "K14"
    ],
    "files": [
      ".claude/scripts/erp_harness/tickets/"
    ],
    "brief": "Rewrite the harness docstrings and typing of erp_harness/tickets/ (acceptance criteria 6, 10 and 11 of docs/tickets/T1.44/TICKET.md). The D576 docstring rule (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'): only Google sections after the summary line, every other detail under Notes:, no \\f. D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object in an annotation; use erp_harness.models.json_types.JsonTypes or precise types. A forced signature missing from FORCED_ANNOTATIONS goes in your result for K19's owner. Any remaining read of the old services folder of `backend/services/<service>` (now `backend/<service>`) goes, since the start rule reads one layout. A renamed product path (D579, docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; tables of K48 and K49) follows its new path. Change no behaviour beyond that, and no public name. Follow AGENT.md 'Harness code' (TKT-33).",
    "done_when": "`uv run pytest tests/conventions/docstrings/test_docstring_sections.py tests/conventions/typing/test_annotations.py -n 2` lists no offender under .claude/scripts/erp_harness/tickets/; `uv run pytest tests/harness/tickets tests/harness/check_ticket tests/harness/planner_facts -n 2` passes, one folder at a time; `python3 .claude/scripts/tickets/tickets.py check T1.44` runs; `uv run ruff check .claude/scripts` passes.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K33",
    "title": "Harness docstrings and typing: verification, checks",
    "agent": "implementer",
    "depends_on": [
      "K18",
      "K13",
      "K21",
      "K14"
    ],
    "files": [
      ".claude/scripts/erp_harness/verification/",
      ".claude/scripts/erp_harness/checks/"
    ],
    "brief": "Rewrite the harness docstrings and typing of erp_harness/verification/ and erp_harness/checks/ (acceptance criteria 2, 10 and 11 of docs/tickets/T1.44/TICKET.md). The D576 docstring rule (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'): only Google sections after the summary line, every other detail under Notes:, no \\f. D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object in an annotation; use erp_harness.models.json_types.JsonTypes or precise types. A forced signature missing from FORCED_ANNOTATIONS goes in your result for K19's owner. Any remaining read of the old services folder of `backend/services/<service>` (now `backend/<service>`) goes. A renamed product path (D579, docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; tables of K48 and K49) follows its new path. Change no behaviour beyond that, and no public name. Follow AGENT.md 'Harness code' (TKT-33).",
    "done_when": "`uv run pytest tests/conventions/docstrings/test_docstring_sections.py tests/conventions/typing/test_annotations.py -n 2` lists no offender under the two folders; `uv run pytest tests/harness/checks tests/harness/verification tests/harness/signals tests/harness/weakening -n 2` passes, one folder at a time; `uv run ruff check .claude/scripts` passes.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K34",
    "title": "erp_models source: docstrings and typing",
    "agent": "implementer",
    "depends_on": [
      "K19",
      "K14",
      "K13",
      "K21",
      "K49",
      "K53"
    ],
    "files": [
      "backend/models/src/erp_models/"
    ],
    "brief": "Bring backend/models/src/erp_models/ to the docstring rule of D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings': only Google sections after the summary line, details under Notes:, no \\f) and to D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md: no Any or object annotation, replaced by JsonValue, precise models or generics). This is acceptance criteria 10 and 11 of docs/tickets/T1.44/TICKET.md. A signature Python or pydantic forces, missing from FORCED_ANNOTATIONS of tests/conventions/helpers.py, goes in your result for K19's owner. Models never log (AGENT.md). Change no behaviour and no public name. The file stand_in_request.py keeps its name: it is listed in ENTITY_NAMED_FILES (D579, docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md). backend/models/importers.yaml belongs to no task: do not edit it. Also (criterion 28, plan change approved by the person on 2026-12-01): rename every method under an \"Internal Helpers Methods\" banner of backend/models/src/erp_models (e.g. RuleVersion's validators, which move above the banners) so that it starts with an underscore, and every caller with it (move a Pydantic validator above the banners instead of renaming it); `uv run pytest tests/conventions/banners -n 2` lists no breach under your files.",
    "done_when": "`uv run pytest tests/conventions/docstrings/test_docstring_sections.py tests/conventions/typing/test_annotations.py -n 2` lists no offender under backend/models/src/; `uv run --package erp-models pytest backend/models/tests -n 2` passes; `uv run mypy backend/models/src` passes.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K35",
    "title": "platform source: endpoints, docstrings, typing and the D578 shape",
    "agent": "implementer",
    "depends_on": [
      "K19",
      "K14",
      "K13",
      "K21",
      "K15",
      "K16",
      "K49"
    ],
    "files": [
      "backend/platform/src/erp_platform/"
    ],
    "brief": "Leave the open platform service passing every new rule of tests/conventions/ (acceptance criteria 8 to 19 of docs/tickets/T1.44/TICKET.md), on the files K49 renamed.\n- D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'): every endpoint an async def, with a docstring of description, a line \\f, then Google sections, and only Google sections after the summary line everywhere else.\n- D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object annotation, replaced by JsonValue or precise models of erp_models.\n- D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md): each service and repository on erp_entities' BaseService and BaseRepository (erp_entities.service.base, erp_entities.storage.base after K49), with five async operations, get in a service and read in a repository, `raise self._unsupported(\"<operation>\")` bodies, the logger last, repositories injected and named after their entity, and Notes: listing the commands and the unsupported operations. The open edition's 405 handler is erp_context's.\nKeep the behaviour, the OpenAPI document and the public names. K41 writes the missing test_unsupported_operations.py files: list them in your result for it. Do not rename any file.\n\nInterface (the tests and the code meet on it): No new module. The services of erp_platform/service/<entity>/<entity>.py (ContractService in service/contracts/contract.py, HealthService in service/health/health.py, ProblemService in service/problems/problem.py) and the repositories of erp_platform/storage/<entity>/<entity>.py (ErrorCodeRepository in storage/catalogs/error_code.py, OpenApiDocumentRepository in storage/contracts/open_api_document.py) keep their public class names and take the D578 shape on erp_entities.service.base.BaseService and erp_entities.storage.base.BaseRepository: async create/get/update/delete/list (service), create/read/update/delete/list (repository), unsupported ones `raise self._unsupported(\"<operation>\")`, `__init__(..., logger: Optional[Logger] = None)`, each repository an `Optional[<X>Repository] = None` parameter. Endpoints: `async def` with docstring description, `\\f`, Google sections.",
    "done_when": "`uv run pytest tests/conventions -n 2` lists no offender under backend/platform/src/, but a missing unsupported-operations test; `uv run --package platform pytest backend/platform/tests -n 2` passes; `uv run mypy backend/platform/src` and `uv run ruff check backend/platform` pass.",
    "interface": "No new module. The services of erp_platform/service/<entity>/<entity>.py (ContractService in service/contracts/contract.py, HealthService in service/health/health.py, ProblemService in service/problems/problem.py) and the repositories of erp_platform/storage/<entity>/<entity>.py (ErrorCodeRepository in storage/catalogs/error_code.py, OpenApiDocumentRepository in storage/contracts/open_api_document.py) keep their public class names and take the D578 shape on erp_entities.service.base.BaseService and erp_entities.storage.base.BaseRepository: async create/get/update/delete/list (service), create/read/update/delete/list (repository), unsupported ones `raise self._unsupported(\"<operation>\")`, `__init__(..., logger: Optional[Logger] = None)`, each repository an `Optional[<X>Repository] = None` parameter. Endpoints: `async def` with docstring description, `\\f`, Google sections.",
    "wave": 4
  },
  {
    "id": "K37",
    "title": "Shared libraries source (config, context, country-rules, entities, lifecycle): docstrings, typing, bases",
    "agent": "implementer",
    "depends_on": [
      "K19",
      "K14",
      "K13",
      "K21",
      "K15",
      "K16",
      "K49",
      "K51",
      "K53",
      "K69"
    ],
    "files": [
      "backend/shared/config/src/",
      "backend/shared/context/src/",
      "backend/shared/country-rules/src/",
      "backend/shared/entities/src/",
      "backend/shared/lifecycle/src/"
    ],
    "brief": "Bring the src folders of erp-config, erp-context, erp-country-rules, erp-entities and erp-lifecycle to the rules of this ticket (acceptance criteria 10 to 14 of docs/tickets/T1.44/TICKET.md).\n- The docstring rule of D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'): only Google sections after the summary line, details under Notes:, no \\f.\n- D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object annotation. A forced signature missing from FORCED_ANNOTATIONS of tests/conventions/helpers.py goes in your result for K19's owner.\n- The bases of erp_entities keep the D578 shape (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md): no __init__, five @abstractmethod async operations, and `_unsupported(operation)`, which logs at ERROR and returns SEOperationNotSupportedError. T1.43 aligned them, so change only what the scanners report.\n- erp_context's 405 handler is the open edition's own (D578, 'each edition's own 405 handler').\nK49 renamed the files (D579, docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md): work on the new names and rename nothing. Change no behaviour and no public name.\n\nInterface (the tests and the code meet on it): No new module. erp_entities keeps BaseService[ResourceT, KeyT: Hashable, CreateT, ChangeT, QueryT] (module erp_entities.service.base, after K49) and BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT] (module erp_entities.storage.base): ABC, no __init__, `_unsupported(self, operation: str) -> SEOperationNotSupportedError`, five @abstractmethod async operations. Every other public class and signature keeps its name; only annotations and docstrings change. Also make every class of the files you own follow AGENT.md 'Logging' as tests/conventions/loggers/test_logger_arguments.py checks it (plan change asked by the person on 2026-12-01): a class outside models that logs takes `logger: Optional[Logger] = None` as its LAST constructor argument and sets `self.logger = logger if logger else getLogger(__name__)` (import Logger and getLogger from logging), or passes logger last to super().__init__; known today: erp_logging's ContextFilter (written with logging.Logger and logging.getLogger), and any breach T1.12 or T1.43 leave behind. `uv run pytest tests/conventions/loggers -n 2` must pass for your files. Also (criterion 28, plan change approved by the person on 2026-12-01): rename every method under an \"Internal Helpers Methods\" banner of the config, context, country-rules and entities libraries so that it starts with an underscore, and every caller with it (move a Pydantic validator above the banners instead of renaming it); `uv run pytest tests/conventions/banners -n 2` lists no breach under your files. Every docstring also lists each parameter but self and cls under Args:, has Returns: (or Yields:) when the function returns a value, and Raises: when its own body raises (AGENT.md 'Docstrings and comments', enforced by DocstringCompletenessScanner of K69: `uv run pytest tests/conventions/docstrings/completeness -n 2`). The one gap of the shared libraries is the __call__ of erp_context/api/middleware/company_context_middleware.py, which raises with no Raises:. (plan change approved by the person, 2026-12-02)",
    "done_when": "`uv run pytest tests/conventions -n 2` lists no offender under the five src folders; `uv run --package <name> pytest <folder>/tests -n 2` passes for erp-config, erp-context, erp-country-rules, erp-entities and erp-lifecycle; `uv run mypy backend/shared/*/src` passes for them.",
    "interface": "No new module. erp_entities keeps BaseService[ResourceT, KeyT: Hashable, CreateT, ChangeT, QueryT] (module erp_entities.service.base, after K49) and BaseRepository[RecordT, KeyT: Hashable, CreateT, ChangeT, QueryT] (module erp_entities.storage.base): ABC, no __init__, `_unsupported(self, operation: str) -> SEOperationNotSupportedError`, five @abstractmethod async operations. Every other public class and signature keeps its name; only annotations and docstrings change.",
    "wave": 4
  },
  {
    "id": "K38",
    "title": "Shared libraries and SDK source (logging, metering, outbox, testing, sdk): docstrings and typing",
    "agent": "implementer",
    "depends_on": [
      "K19",
      "K14",
      "K13",
      "K21",
      "K49",
      "K51",
      "K53"
    ],
    "files": [
      "backend/shared/logging/src/",
      "backend/shared/metering/src/",
      "backend/shared/outbox/src/",
      "backend/shared/testing/src/",
      "sdk/src/"
    ],
    "brief": "Bring the src folders of erp-logging, erp-metering, erp-outbox, erp-testing and the SDK to the docstring rule of D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings': only Google sections after the summary line, details under Notes:, no \\f) and to D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md: no Any or object annotation, replaced by JsonValue, precise models, generics or a Protocol). This is acceptance criteria 10 and 11 of docs/tickets/T1.44/TICKET.md. A signature that logging or another third-party base forces, missing from FORCED_ANNOTATIONS of tests/conventions/helpers.py, goes in your result for K19's owner. K49 renamed the files (D579, docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md): work on the new names and rename nothing. Change no behaviour and no public name. Also make every class of the files you own follow AGENT.md 'Logging' as tests/conventions/loggers/test_logger_arguments.py checks it (plan change asked by the person on 2026-12-01): a class outside models that logs takes `logger: Optional[Logger] = None` as its LAST constructor argument and sets `self.logger = logger if logger else getLogger(__name__)` (import Logger and getLogger from logging), or passes logger last to super().__init__; known today: erp_logging's ContextFilter (written with logging.Logger and logging.getLogger), and any breach T1.12 or T1.43 leave behind. `uv run pytest tests/conventions/loggers -n 2` must pass for your files. Also (criterion 28, plan change approved by the person on 2026-12-01): rename every method under an \"Internal Helpers Methods\" banner of the logging, metering, outbox and testing libraries and the SDK (e.g. erp_testing's StandInHandler: stand_in_server, read_body, send_answer, empty_body, handle_method) so that it starts with an underscore, and every caller with it (move a Pydantic validator above the banners instead of renaming it); `uv run pytest tests/conventions/banners -n 2` lists no breach under your files.",
    "done_when": "`uv run pytest tests/conventions/docstrings/test_docstring_sections.py tests/conventions/typing/test_annotations.py -n 2` lists no offender under the five src folders; `uv run --package <name> pytest <folder>/tests -n 2` passes for erp-logging, erp-metering, erp-outbox, erp-testing and erp-sdk; `uv run mypy backend/shared/*/src sdk/src` passes.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K54",
    "title": "CI docstrings and typing: agent_fix, bugs, revisions",
    "agent": "implementer",
    "depends_on": [
      "K18",
      "K13",
      "K21",
      "K14"
    ],
    "files": [
      ".github/scripts/erp_ci/agent_fix/",
      ".github/scripts/erp_ci/bugs/",
      ".github/scripts/erp_ci/revisions/"
    ],
    "brief": "Bring the listed folders of erp_ci to the rules this ticket adds (acceptance criteria 9, 10 and 11 of docs/tickets/T1.44/TICKET.md). The D576 docstring rule (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'): only Google sections after the summary line, every other detail under Notes:, no \\f. D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object in an annotation, replaced by erp_ci.models.json_types.JsonTypes.Value or JsonTypes.Object, a precise dataclass, a generic or a Protocol. A forced signature missing from FORCED_ANNOTATIONS of tests/conventions/helpers.py goes in your result for K19's owner. A path of a product file renamed by D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; tables of K48 and K49) follows its new path. Change no behaviour, no printed output and no public name. Follow AGENT.md 'Harness code'. (plan change approved by the person, 2026-12-02: these three folders had no owner.)",
    "done_when": "`uv run pytest tests/conventions/docstrings/test_docstring_sections.py tests/conventions/typing/test_annotations.py -n 2` lists no offender under the listed folders; `uv run pytest tests/ci/fix_pull_request tests/ci/fix_test_first tests/ci/product_ticket tests/ci/bug_comment tests/ci/bug_reproduction tests/ci/maintainer_comment tests/ci/record_approval tests/ci/report_revision -n 2` passes, one folder at a time; `uv run ruff check .github/scripts` passes.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K60",
    "title": "frontend/devops: entity folders and one module per purpose (D580)",
    "agent": "frontend-implementer",
    "depends_on": [
      "K56"
    ],
    "files": [
      "frontend/devops/src/",
      "frontend/devops/tests/",
      "frontend/devops/e2e/",
      "docs/tickets/T1.44/tests-evidences/folders-frontend-devops.yaml"
    ],
    "brief": "Apply D580 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md) to frontend/devops: in src/api/, src/components/, src/composables/, src/stores/, src/views/ and src/locales/, every file moves into a sub-folder named after its entity in camelCase (as src/views/agentTeam/ already is), or into shared/ when several entities use it; src/ holds one module per purpose: merge StateBadge.vue (src/components/, src/views/agentTeam/shared/, src/work/), useOnline.ts (src/network/, src/work/), and LoadProgress.vue, OfflineBanner.vue and PlaceholderRows.vue (src/components/ and src/components/states/) into one each, and any other copy FrontEndFolderScanner.duplicate_names reports; every import, route, i18n loader path, unit test (tests/ follows src/) and Playwright test (e2e/ follows the views) follows. Write docs/tickets/T1.44/tests-evidences/folders-frontend-devops.yaml, the `moves:` list ({from, to}) of every moved file. Change no behaviour, no screen and no public prop or test identifier (data-testid, data-state); a merged copy keeps one implementation and the props and identifiers its callers use. Follow AGENT.md 'Front ends' and D407 (docs/specs/06-decisions/technical/d407-front-end.md). (plan change approved by the person, 2026-12-02)",
    "done_when": "`uv run pytest tests/conventions/front_ends -n 2` lists no offender under frontend/devops; `pnpm --filter ./frontend/devops run lint`, `run typecheck` and `run test` pass; every Playwright test of frontend/devops/e2e/ is kept and listed by `pnpm --filter ./frontend/devops exec playwright test --list`.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K61",
    "title": "frontend/backoffice: entity folders (D580)",
    "agent": "frontend-implementer",
    "depends_on": [
      "K56"
    ],
    "files": [
      "frontend/backoffice/src/",
      "frontend/backoffice/tests/",
      "frontend/backoffice/e2e/",
      "docs/tickets/T1.44/tests-evidences/folders-frontend-backoffice.yaml"
    ],
    "brief": "Apply D580 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md) to frontend/backoffice: in src/api/, src/components/, src/composables/, src/stores/, src/views/ and src/locales/, every file moves into a sub-folder named after its entity in camelCase (as src/views/agentTeam/ already is), or into shared/ when several entities use it; src/ holds one module per purpose: merge any copy FrontEndFolderScanner.duplicate_names reports; every import, route, i18n loader path, unit test (tests/ follows src/) and Playwright test (e2e/ follows the views) follows. Write docs/tickets/T1.44/tests-evidences/folders-frontend-backoffice.yaml, the `moves:` list ({from, to}) of every moved file. Change no behaviour, no screen and no public prop or test identifier (data-testid, data-state); a merged copy keeps one implementation and the props and identifiers its callers use. Follow AGENT.md 'Front ends' and D407 (docs/specs/06-decisions/technical/d407-front-end.md). (plan change approved by the person, 2026-12-02)",
    "done_when": "`uv run pytest tests/conventions/front_ends -n 2` lists no offender at all; `pnpm --filter ./frontend/backoffice run lint`, `run typecheck` and `run test` pass; every Playwright test of frontend/backoffice/e2e/ is kept and listed by `pnpm --filter ./frontend/backoffice exec playwright test --list`.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K65",
    "title": "devops service: docstrings, typing and the D578 shape",
    "agent": "implementer",
    "depends_on": [
      "K19",
      "K14",
      "K13",
      "K21",
      "K15",
      "K16",
      "K48",
      "K51",
      "K53",
      "K69"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/"
    ],
    "brief": "Part of the split of K27 (plan change approved by the person, 2026-12-02) by layer: this task owns service/ of backend/devops/src/erp_devops only; a finding in another layer goes in your result for its owner (K27 api/, K65 service/, K66 storage/, entities/ and lifecycle/, K67 models/). Leave the closed devops service passing every new rule of tests/conventions/ (acceptance criteria 8 to 19 of docs/tickets/T1.44/TICKET.md), on the files K48 renamed.\n- D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'): every endpoint of api/ is an async def, and its docstring is the OpenAPI description, a line \\f, then Google sections. No \\f elsewhere. In every docstring, only Google sections follow the summary line.\n- D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object annotation. For example, the body of UserTicketRepository._post(self, path: str, body: Dict[str, object]) becomes pydantic's JsonValue or a precise model. devops imports no erp_models (D388, docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md, the AGPL boundary).\n- D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md): five async operations; get in a service and read in a repository; `_unsupported` returning the error, and `raise self._unsupported(\"<operation>\")` bodies; the logger last; repositories injected and named after their entity; Notes: listing the commands and the unsupported operations. Its bases of erp_devops/entities/ have no __init__.\nT1.40 built most of it, so change only what the scanners report, and keep the behaviour and the OpenAPI document (tests/api/test_openapi.py). K40 writes the missing test_unsupported_operations.py files: list them in your result for it. Do not rename any file.\n\nInterface (the tests and the code meet on it): No new module. The services of erp_devops/service/<entity>/<entity>.py and the repositories of erp_devops/storage/<entity>/<entity>.py (D579 names, after K48) keep their public class names and take the D578 shape: BaseService[ResourceT, KeyT, CreateT, ChangeT, QueryT] of erp_devops/entities/services/base.py and BaseRepository[RecordT, KeyT, CreateT, ChangeT, QueryT] of erp_devops/entities/repositories/base.py (no __init__, `_unsupported(self, operation: str) -> SEOperationNotSupportedError`), async create/get/update/delete/list (service) and create/read/update/delete/list (repository), `__init__(..., logger: Optional[Logger] = None)`, each repository an `Optional[<X>Repository] = None` parameter. Endpoints: `async def` with docstring description, `\\f`, Google sections. Also make every class of the files you own follow AGENT.md 'Logging' as tests/conventions/loggers/test_logger_arguments.py checks it (plan change asked by the person on 2026-12-01): a class outside models that logs takes `logger: Optional[Logger] = None` as its LAST constructor argument and sets `self.logger = logger if logger else getLogger(__name__)` (import Logger and getLogger from logging), or passes logger last to super().__init__; known today: erp_logging's ContextFilter (written with logging.Logger and logging.getLogger), and any breach T1.12 or T1.43 leave behind. `uv run pytest tests/conventions/loggers -n 2` must pass for your files. Also (plan change approved by the person on 2026-12-01, criterion 27, no redundancy): T1.12 left the runs router building its own application/problem+json answers through `RunProblemBuilder` (api/v1/runs/run_problem_builder.py, renamed by K48), beside devops' `ProblemHandler` family (api/exception_handlers/), which answers from the error catalogue. Fold it in: the runs router raises its errors and lets the registered `ProblemHandler` answer them, each with a code added to devops' error catalogue (conf/catalogs/), keeping the fields at fault in the answer as the handler's body allows; delete `RunProblemBuilder` and its module, and leave no other hand-built problem+json body under backend/devops/src. Also (criterion 28, plan change approved by the person on 2026-12-01): rename every method under an \"Internal Helpers Methods\" banner of backend/devops/src/erp_devops (e.g. Masker.collect, collect_texts, mask_text, mask_node, mask_with in service/masking/masker.py, YamlCatalog.read_mapping) so that it starts with an underscore, and every caller with it (move a Pydantic validator above the banners instead of renaming it); `uv run pytest tests/conventions/banners -n 2` lists no breach under your files. Every docstring also lists each parameter but self and cls under Args:, has Returns: (or Yields:) when the function returns a value, and Raises: when its own body raises (AGENT.md 'Docstrings and comments', enforced by DocstringCompletenessScanner of K69: `uv run pytest tests/conventions/docstrings/completeness -n 2`).",
    "done_when": "`uv run pytest tests/conventions -n 2` and `uv run pytest tests/conventions/docstrings/completeness -n 2` list no offender under backend/devops/src/erp_devops/service/ but a missing unsupported-operations test; `uv run --package devops pytest backend/devops/tests -n 2` passes; `uv run mypy backend/devops/src` and `uv run ruff check backend/devops` pass.",
    "interface": "No new module. The services of erp_devops/service/<entity>/<entity>.py and the repositories of erp_devops/storage/<entity>/<entity>.py (D579 names, after K48) keep their public class names and take the D578 shape: BaseService[ResourceT, KeyT, CreateT, ChangeT, QueryT] of erp_devops/entities/services/base.py and BaseRepository[RecordT, KeyT, CreateT, ChangeT, QueryT] of erp_devops/entities/repositories/base.py (no __init__, `_unsupported(self, operation: str) -> SEOperationNotSupportedError`), async create/get/update/delete/list (service) and create/read/update/delete/list (repository), `__init__(..., logger: Optional[Logger] = None)`, each repository an `Optional[<X>Repository] = None` parameter. Endpoints: `async def` with docstring description, `\\f`, Google sections.",
    "wave": 4
  },
  {
    "id": "K66",
    "title": "devops storage, entities and lifecycle: docstrings, typing and the D578 shape",
    "agent": "implementer",
    "depends_on": [
      "K19",
      "K14",
      "K13",
      "K21",
      "K15",
      "K16",
      "K48",
      "K51",
      "K53",
      "K69"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/",
      "backend/devops/src/erp_devops/entities/",
      "backend/devops/src/erp_devops/lifecycle/"
    ],
    "brief": "Part of the split of K27 (plan change approved by the person, 2026-12-02) by layer: this task owns storage/, entities/ and lifecycle/ of backend/devops/src/erp_devops only; a finding in another layer goes in your result for its owner (K27 api/, K65 service/, K66 storage/, entities/ and lifecycle/, K67 models/). Leave the closed devops service passing every new rule of tests/conventions/ (acceptance criteria 8 to 19 of docs/tickets/T1.44/TICKET.md), on the files K48 renamed.\n- D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'): every endpoint of api/ is an async def, and its docstring is the OpenAPI description, a line \\f, then Google sections. No \\f elsewhere. In every docstring, only Google sections follow the summary line.\n- D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object annotation. For example, the body of UserTicketRepository._post(self, path: str, body: Dict[str, object]) becomes pydantic's JsonValue or a precise model. devops imports no erp_models (D388, docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md, the AGPL boundary).\n- D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md): five async operations; get in a service and read in a repository; `_unsupported` returning the error, and `raise self._unsupported(\"<operation>\")` bodies; the logger last; repositories injected and named after their entity; Notes: listing the commands and the unsupported operations. Its bases of erp_devops/entities/ have no __init__.\nT1.40 built most of it, so change only what the scanners report, and keep the behaviour and the OpenAPI document (tests/api/test_openapi.py). K40 writes the missing test_unsupported_operations.py files: list them in your result for it. Do not rename any file.\n\nInterface (the tests and the code meet on it): No new module. The services of erp_devops/service/<entity>/<entity>.py and the repositories of erp_devops/storage/<entity>/<entity>.py (D579 names, after K48) keep their public class names and take the D578 shape: BaseService[ResourceT, KeyT, CreateT, ChangeT, QueryT] of erp_devops/entities/services/base.py and BaseRepository[RecordT, KeyT, CreateT, ChangeT, QueryT] of erp_devops/entities/repositories/base.py (no __init__, `_unsupported(self, operation: str) -> SEOperationNotSupportedError`), async create/get/update/delete/list (service) and create/read/update/delete/list (repository), `__init__(..., logger: Optional[Logger] = None)`, each repository an `Optional[<X>Repository] = None` parameter. Endpoints: `async def` with docstring description, `\\f`, Google sections. Also make every class of the files you own follow AGENT.md 'Logging' as tests/conventions/loggers/test_logger_arguments.py checks it (plan change asked by the person on 2026-12-01): a class outside models that logs takes `logger: Optional[Logger] = None` as its LAST constructor argument and sets `self.logger = logger if logger else getLogger(__name__)` (import Logger and getLogger from logging), or passes logger last to super().__init__; known today: erp_logging's ContextFilter (written with logging.Logger and logging.getLogger), and any breach T1.12 or T1.43 leave behind. `uv run pytest tests/conventions/loggers -n 2` must pass for your files. Also (plan change approved by the person on 2026-12-01, criterion 27, no redundancy): T1.12 left the runs router building its own application/problem+json answers through `RunProblemBuilder` (api/v1/runs/run_problem_builder.py, renamed by K48), beside devops' `ProblemHandler` family (api/exception_handlers/), which answers from the error catalogue. Fold it in: the runs router raises its errors and lets the registered `ProblemHandler` answer them, each with a code added to devops' error catalogue (conf/catalogs/), keeping the fields at fault in the answer as the handler's body allows; delete `RunProblemBuilder` and its module, and leave no other hand-built problem+json body under backend/devops/src. Also (criterion 28, plan change approved by the person on 2026-12-01): rename every method under an \"Internal Helpers Methods\" banner of backend/devops/src/erp_devops (e.g. Masker.collect, collect_texts, mask_text, mask_node, mask_with in service/masking/masker.py, YamlCatalog.read_mapping) so that it starts with an underscore, and every caller with it (move a Pydantic validator above the banners instead of renaming it); `uv run pytest tests/conventions/banners -n 2` lists no breach under your files. Every docstring also lists each parameter but self and cls under Args:, has Returns: (or Yields:) when the function returns a value, and Raises: when its own body raises (AGENT.md 'Docstrings and comments', enforced by DocstringCompletenessScanner of K69: `uv run pytest tests/conventions/docstrings/completeness -n 2`). Also (plan change approved by the person on 2026-12-02, after wave 4): what tests/conventions/entity_folders/ (D580) reports under your folders is K57's, which runs after you and moves and renames: the files to split into one folder per entity (storage/budgets/ into budget_notice/ and request_budget/), the repository classes that must name their folder's entity (AgentRightRepository and AgentRunRepository in devops_agent_right/ and devops_agent_run/), and the exceptions files named after those families. Leave them and list them in your result for K57. CopyRepository's public methods beyond the five operations (profile, snapshot, saved_copy, append_read, reads), which service/copies/ calls, are K40's: list them for it too.",
    "done_when": "`uv run pytest tests/conventions -n 2` and `uv run pytest tests/conventions/docstrings/completeness -n 2` list no offender under backend/devops/src/erp_devops/storage/, backend/devops/src/erp_devops/entities/, backend/devops/src/erp_devops/lifecycle/ but a missing unsupported-operations test, the D580 findings left to K57 and CopyRepository's extra public methods left to K40; `uv run --package devops pytest backend/devops/tests -n 2` passes; `uv run mypy backend/devops/src` and `uv run ruff check backend/devops` pass.",
    "interface": "No new module. The services of erp_devops/service/<entity>/<entity>.py and the repositories of erp_devops/storage/<entity>/<entity>.py (D579 names, after K48) keep their public class names and take the D578 shape: BaseService[ResourceT, KeyT, CreateT, ChangeT, QueryT] of erp_devops/entities/services/base.py and BaseRepository[RecordT, KeyT, CreateT, ChangeT, QueryT] of erp_devops/entities/repositories/base.py (no __init__, `_unsupported(self, operation: str) -> SEOperationNotSupportedError`), async create/get/update/delete/list (service) and create/read/update/delete/list (repository), `__init__(..., logger: Optional[Logger] = None)`, each repository an `Optional[<X>Repository] = None` parameter. Endpoints: `async def` with docstring description, `\\f`, Google sections.",
    "wave": 4
  },
  {
    "id": "K67",
    "title": "devops models: docstrings and typing",
    "agent": "implementer",
    "depends_on": [
      "K19",
      "K14",
      "K13",
      "K21",
      "K15",
      "K16",
      "K48",
      "K51",
      "K53",
      "K69"
    ],
    "files": [
      "backend/devops/src/erp_devops/models/"
    ],
    "brief": "Part of the split of K27 (plan change approved by the person, 2026-12-02) by layer: this task owns models/ of backend/devops/src/erp_devops only; a finding in another layer goes in your result for its owner (K27 api/, K65 service/, K66 storage/, entities/ and lifecycle/, K67 models/). Leave the closed devops service passing every new rule of tests/conventions/ (acceptance criteria 8 to 19 of docs/tickets/T1.44/TICKET.md), on the files K48 renamed.\n- D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Endpoints and docstrings'): every endpoint of api/ is an async def, and its docstring is the OpenAPI description, a line \\f, then Google sections. No \\f elsewhere. In every docstring, only Google sections follow the summary line.\n- D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no Any or object annotation. For example, the body of UserTicketRepository._post(self, path: str, body: Dict[str, object]) becomes pydantic's JsonValue or a precise model. devops imports no erp_models (D388, docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md, the AGPL boundary).\n- D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md): five async operations; get in a service and read in a repository; `_unsupported` returning the error, and `raise self._unsupported(\"<operation>\")` bodies; the logger last; repositories injected and named after their entity; Notes: listing the commands and the unsupported operations. Its bases of erp_devops/entities/ have no __init__.\nT1.40 built most of it, so change only what the scanners report, and keep the behaviour and the OpenAPI document (tests/api/test_openapi.py). K40 writes the missing test_unsupported_operations.py files: list them in your result for it. Do not rename any file.\n\nInterface (the tests and the code meet on it): No new module. The services of erp_devops/service/<entity>/<entity>.py and the repositories of erp_devops/storage/<entity>/<entity>.py (D579 names, after K48) keep their public class names and take the D578 shape: BaseService[ResourceT, KeyT, CreateT, ChangeT, QueryT] of erp_devops/entities/services/base.py and BaseRepository[RecordT, KeyT, CreateT, ChangeT, QueryT] of erp_devops/entities/repositories/base.py (no __init__, `_unsupported(self, operation: str) -> SEOperationNotSupportedError`), async create/get/update/delete/list (service) and create/read/update/delete/list (repository), `__init__(..., logger: Optional[Logger] = None)`, each repository an `Optional[<X>Repository] = None` parameter. Endpoints: `async def` with docstring description, `\\f`, Google sections. Also make every class of the files you own follow AGENT.md 'Logging' as tests/conventions/loggers/test_logger_arguments.py checks it (plan change asked by the person on 2026-12-01): a class outside models that logs takes `logger: Optional[Logger] = None` as its LAST constructor argument and sets `self.logger = logger if logger else getLogger(__name__)` (import Logger and getLogger from logging), or passes logger last to super().__init__; known today: erp_logging's ContextFilter (written with logging.Logger and logging.getLogger), and any breach T1.12 or T1.43 leave behind. `uv run pytest tests/conventions/loggers -n 2` must pass for your files. Also (plan change approved by the person on 2026-12-01, criterion 27, no redundancy): T1.12 left the runs router building its own application/problem+json answers through `RunProblemBuilder` (api/v1/runs/run_problem_builder.py, renamed by K48), beside devops' `ProblemHandler` family (api/exception_handlers/), which answers from the error catalogue. Fold it in: the runs router raises its errors and lets the registered `ProblemHandler` answer them, each with a code added to devops' error catalogue (conf/catalogs/), keeping the fields at fault in the answer as the handler's body allows; delete `RunProblemBuilder` and its module, and leave no other hand-built problem+json body under backend/devops/src. Also (criterion 28, plan change approved by the person on 2026-12-01): rename every method under an \"Internal Helpers Methods\" banner of backend/devops/src/erp_devops (e.g. Masker.collect, collect_texts, mask_text, mask_node, mask_with in service/masking/masker.py, YamlCatalog.read_mapping) so that it starts with an underscore, and every caller with it (move a Pydantic validator above the banners instead of renaming it); `uv run pytest tests/conventions/banners -n 2` lists no breach under your files. Every docstring also lists each parameter but self and cls under Args:, has Returns: (or Yields:) when the function returns a value, and Raises: when its own body raises (AGENT.md 'Docstrings and comments', enforced by DocstringCompletenessScanner of K69: `uv run pytest tests/conventions/docstrings/completeness -n 2`).",
    "done_when": "`uv run pytest tests/conventions -n 2` and `uv run pytest tests/conventions/docstrings/completeness -n 2` list no offender under backend/devops/src/erp_devops/models/ but a missing unsupported-operations test; `uv run --package devops pytest backend/devops/tests -n 2` passes; `uv run mypy backend/devops/src` and `uv run ruff check backend/devops` pass.",
    "interface": "No new module. The services of erp_devops/service/<entity>/<entity>.py and the repositories of erp_devops/storage/<entity>/<entity>.py (D579 names, after K48) keep their public class names and take the D578 shape: BaseService[ResourceT, KeyT, CreateT, ChangeT, QueryT] of erp_devops/entities/services/base.py and BaseRepository[RecordT, KeyT, CreateT, ChangeT, QueryT] of erp_devops/entities/repositories/base.py (no __init__, `_unsupported(self, operation: str) -> SEOperationNotSupportedError`), async create/get/update/delete/list (service) and create/read/update/delete/list (repository), `__init__(..., logger: Optional[Logger] = None)`, each repository an `Optional[<X>Repository] = None` parameter. Endpoints: `async def` with docstring description, `\\f`, Google sections.",
    "wave": 4
  },
  {
    "id": "K39",
    "title": "Typing of the repository's harness tests",
    "agent": "implementer",
    "depends_on": [
      "K18",
      "K21",
      "K17",
      "K22",
      "K07",
      "K08",
      "K09",
      "K11"
    ],
    "files": [
      "tests/harness/"
    ],
    "brief": "Replace every Any and object annotation of tests/harness/ (acceptance criterion 11 of docs/tickets/T1.44/TICKET.md; D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md: every existing use is replaced, the harness's included). Use erp_harness.models.json_types.JsonTypes, erp_ci.models.json_types.JsonTypes, precise types or generics. A signature pytest or Python forces, missing from FORCED_ANNOTATIONS of tests/conventions/helpers.py, goes in your result for K19's owner. A fixture or string naming a product file renamed by D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; tables of K48 and K49) follows its new path. Change no assertion's meaning. Tests need no docstrings (AGENT.md, Tests).",
    "done_when": "`uv run pytest tests/conventions/typing/test_annotations.py -n 2` lists no offender under tests/harness/; `uv run pytest tests/harness -n 2` passes, one folder at a time.",
    "interface": "",
    "wave": 5
  },
  {
    "id": "K40",
    "title": "devops tests: typing and the unsupported-operations tests",
    "agent": "implementer",
    "depends_on": [
      "K27",
      "K48",
      "K53",
      "K65",
      "K66",
      "K67"
    ],
    "files": [
      "backend/devops/tests/"
    ],
    "brief": "Finish backend/devops/tests/ for this ticket (acceptance criteria 11 and 18 of docs/tickets/T1.44/TICKET.md).\n- D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): replace every Any and object annotation, using pydantic's JsonValue or precise types; devops imports no erp_models (D388, docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md).\n- D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md): each service and repository with an unsupported operation gets a parametrised test_unsupported_operations.py in the test folder that mirrors it (tests/service/<entity>/, tests/storage/<entity>/), asserting pytest.raises(SEOperationNotSupportedError) for each unsupported operation. Use K27's result for the list.\nThe test files keep the names K48 gave them (D579, docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md). Respect the five-file limit of a folder: a full folder gets a sub-folder (AGENT.md, File shape). Prefer real objects to mocks (AGENT.md, Tests). Also (criterion 27): rewrite the runs router tests that asserted `RunProblemBuilder`'s bodies so they assert the catalogue answers of `ProblemHandler` (code, status, fields at fault), and delete any test of `RunProblemBuilder`. Also (criterion 28, plan change approved by the person on 2026-12-01): rename every method under an \"Internal Helpers Methods\" banner of backend/devops/tests (e.g. tests/support/stand_in/stand_in_handler.py's respond) so that it starts with an underscore, and every caller with it (move a Pydantic validator above the banners instead of renaming it); `uv run pytest tests/conventions/banners -n 2` lists no breach under your files. Also (plan change approved by the person on 2026-12-02, after wave 5): write test_unsupported_operations.py for BudgetNoticeRepository, RequestBudgetRepository, ConfigurationRepository, UserTicketRepository and VulnerabilityRepository too, in their tests/storage/<entity>/ folders. CopyRepository's public methods beyond the five operations and CopyReadService.read are K57's, which runs after you: leave backend/devops/src/ unchanged, keep the copy tests on today's names, and list the entities findings on CopyRepository and CopyReadService in your result for K57.",
    "done_when": "`uv run pytest tests/conventions/typing/test_annotations.py tests/conventions/entities tests/conventions/file_names -n 2` lists no offender under backend/devops/ but the CopyRepository and CopyReadService findings left to K57; `uv run --package devops pytest backend/devops/tests -n 2` passes.",
    "interface": "",
    "wave": 5
  },
  {
    "id": "K41",
    "title": "Typing of the open packages' tests, and platform's unsupported-operations tests",
    "agent": "implementer",
    "depends_on": [
      "K35",
      "K34",
      "K37",
      "K38",
      "K21",
      "K16",
      "K49",
      "K53"
    ],
    "files": [
      "backend/models/tests/",
      "backend/platform/tests/",
      "backend/shared/config/tests/",
      "backend/shared/context/tests/",
      "backend/shared/country-rules/tests/",
      "backend/shared/entities/tests/",
      "backend/shared/lifecycle/tests/",
      "backend/shared/logging/tests/",
      "backend/shared/metering/tests/",
      "backend/shared/outbox/tests/",
      "backend/shared/testing/tests/",
      "sdk/tests/"
    ],
    "brief": "Finish the tests of the open packages for this ticket (acceptance criteria 11 and 18 of docs/tickets/T1.44/TICKET.md).\n- D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): replace every Any and object annotation of the listed tests folders with JsonValue, precise models or generics. A signature pytest forces, missing from FORCED_ANNOTATIONS, goes in your result for K19's owner.\n- D578 (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md): each platform service and repository with an unsupported operation gets a parametrised test_unsupported_operations.py in the folder that mirrors it, asserting pytest.raises(SEOperationNotSupportedError). Use K35's result for the list.\nThe test files keep the names K49 gave them (D579, docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md). Respect the five-file limit of a folder. Prefer real objects to mocks (AGENT.md, Tests). Also (criterion 28, plan change approved by the person on 2026-12-01): rename every method under an \"Internal Helpers Methods\" banner of the open packages' tests so that it starts with an underscore, and every caller with it (move a Pydantic validator above the banners instead of renaming it); `uv run pytest tests/conventions/banners -n 2` lists no breach under your files.",
    "done_when": "`uv run pytest tests/conventions/typing/test_annotations.py tests/conventions/entities tests/conventions/file_names -n 2` lists no offender under the listed folders; `uv run --package <name> pytest <folder>/tests -n 2` passes for each listed package.",
    "interface": "",
    "wave": 5
  },
  {
    "id": "K42",
    "title": "Typing of the repository's CI, infra, layout and conventions tests",
    "agent": "implementer",
    "depends_on": [
      "K18",
      "K21",
      "K24",
      "K19",
      "K22",
      "K47",
      "K48",
      "K49"
    ],
    "files": [
      "tests/ci/",
      "tests/infra/",
      "tests/layout/test_pnpm_workspace.py",
      "tests/layout/test_uv_workspace.py",
      "tests/layout/test_folder_readmes.py",
      "tests/layout/test_readme_quick_start.py",
      "tests/conventions/entrypoints/command_line_scanner.py",
      "tests/conventions/harness/test_harness_scanner.py",
      "tests/conventions/convention_scanner.py",
      "tests/conventions/test_structure.py",
      "tests/conventions/test_layers.py",
      "tests/conventions/test_attribute_names.py"
    ],
    "brief": "Replace every Any and object annotation of the listed tests (acceptance criterion 11 of docs/tickets/T1.44/TICKET.md; D577, docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md). Use erp_ci.models.json_types.JsonTypes, erp_harness.models.json_types.JsonTypes, JsonValue, precise types or generics. A forced signature missing from FORCED_ANNOTATIONS goes in your result for K19's owner. In the same files, any remaining reading of the old services folder of `backend/services/<service>` (now `backend/<service>`) goes (D576, docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md). A fixture, string or import naming a product file renamed by D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; tables of K48 and K49) follows its new path, including every file K48 or K49 listed in its result as changed by move_modules outside its folders. Change no assertion's meaning.",
    "done_when": "`uv run pytest tests/conventions/typing/test_annotations.py -n 2` lists no offender under tests/ci/, tests/infra/, tests/layout/ or tests/conventions/; `uv run pytest tests/ci tests/infra tests/layout tests/conventions -n 2` passes, one folder at a time.",
    "interface": "",
    "wave": 5
  },
  {
    "id": "K62",
    "title": "AGENT.md: one folder per entity and complete docstring sections",
    "agent": "doc-writer",
    "depends_on": [
      "K23",
      "K56",
      "K69"
    ],
    "files": [
      "AGENT.md"
    ],
    "brief": "Update AGENT.md with D580 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md, Consequences): File shape gains the one-folder-per-entity rule as D580 words it, Front ends gains the entity sub-folders, shared/ and one-module-per-purpose rule, and Rules a test enforces gains both with their links. 'Docstrings and comments' says that Args: lists every parameter but self and cls, Returns: (or Yields:) goes with every function that returns a value and Raises: with every one whose body raises, and Rules a test enforces gains that rule (tests/conventions/docstrings/completeness/). Keep K23's changes; change nothing else. (plan change approved by the person, 2026-12-02)",
    "done_when": "`grep -n 'one folder per entity\\|shared/\\|Args:' AGENT.md` shows the new rules in File shape, Front ends, Docstrings and comments and Rules a test enforces; `uv run pytest tests/layout/test_repository_paths.py -n 2` passes on AGENT.md.",
    "interface": "",
    "wave": 5
  },
  {
    "id": "K64",
    "title": "READMEs of the front ends after the D580 moves",
    "agent": "doc-writer",
    "depends_on": [
      "K60",
      "K61"
    ],
    "files": [
      "frontend/devops/README.md",
      "frontend/devops/.graphify/",
      "frontend/backoffice/README.md",
      "frontend/backoffice/.graphify/"
    ],
    "brief": "Update the READMEs of frontend/devops and frontend/backoffice and redraw their graphs (TKT-29, the readme skill): the structure trees and the How it works links follow the moves of D580 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md; docs/tickets/T1.44/tests-evidences/folders-frontend-devops.yaml and folders-frontend-backoffice.yaml), and the merged modules are named once. Redraw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`. frontend/README.md is a container README: leave it to integrate. (plan change approved by the person, 2026-12-02)",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder frontend/devops` and `python3 .claude/scripts/docs/readmes.py check --folder frontend/backoffice` print nothing.",
    "interface": "",
    "wave": 5
  },
  {
    "id": "K70",
    "title": "CI docstrings: Args, Returns and Raises (agent_fix to github)",
    "agent": "implementer",
    "depends_on": [
      "K69",
      "K24",
      "K25",
      "K26",
      "K54"
    ],
    "files": [
      ".github/scripts/erp_ci/__init__.py",
      ".github/scripts/erp_ci/agent_fix/",
      ".github/scripts/erp_ci/agents/",
      ".github/scripts/erp_ci/api/",
      ".github/scripts/erp_ci/bugs/",
      ".github/scripts/erp_ci/changes/",
      ".github/scripts/erp_ci/commands/",
      ".github/scripts/erp_ci/contracts/",
      ".github/scripts/erp_ci/feature_study/",
      ".github/scripts/erp_ci/github/"
    ],
    "brief": "Complete the docstrings of the listed folders: Every docstring also lists each parameter but self and cls under Args:, has Returns: (or Yields:) when the function returns a value, and Raises: when its own body raises (AGENT.md 'Docstrings and comments', enforced by DocstringCompletenessScanner of K69: `uv run pytest tests/conventions/docstrings/completeness -n 2`). Write what is true of the code; change no code, no behaviour and no printed output. Follow AGENT.md 'Harness code' and 'Docstrings and comments' (types in parentheses, British English). (plan change approved by the person, 2026-12-02) Interface: No new module and no signature change: docstrings only, every class, function and signature kept as it is.",
    "done_when": "`uv run pytest tests/conventions/docstrings -n 2` lists no offender under the listed folders; `uv run ruff check .github/scripts` passes; `uv run pytest tests/ci -n 2` passes, one folder at a time for the folders of the listed code.",
    "interface": "No new module and no signature change: docstrings only, every class, function and signature kept as it is.",
    "wave": 5
  },
  {
    "id": "K71",
    "title": "CI docstrings: Args, Returns and Raises (models to triage)",
    "agent": "implementer",
    "depends_on": [
      "K69",
      "K24",
      "K25",
      "K26",
      "K54"
    ],
    "files": [
      ".github/scripts/erp_ci/models/",
      ".github/scripts/erp_ci/pulls/",
      ".github/scripts/erp_ci/releases/",
      ".github/scripts/erp_ci/repository/",
      ".github/scripts/erp_ci/revisions/",
      ".github/scripts/erp_ci/runs/",
      ".github/scripts/erp_ci/spec_checks/",
      ".github/scripts/erp_ci/specs/",
      ".github/scripts/erp_ci/triage/"
    ],
    "brief": "Complete the docstrings of the listed folders: Every docstring also lists each parameter but self and cls under Args:, has Returns: (or Yields:) when the function returns a value, and Raises: when its own body raises (AGENT.md 'Docstrings and comments', enforced by DocstringCompletenessScanner of K69: `uv run pytest tests/conventions/docstrings/completeness -n 2`). Write what is true of the code; change no code, no behaviour and no printed output. Follow AGENT.md 'Harness code' and 'Docstrings and comments' (types in parentheses, British English). Also bring .github/scripts/erp_ci/models/commands/model_importers_command.py to the D576 docstring rule: its 'Usage:' text goes under Notes: (the one offender of test_docstring_sections.py no task owned). (plan change approved by the person, 2026-12-02)",
    "done_when": "`uv run pytest tests/conventions/docstrings -n 2` lists no offender under the listed folders; `uv run ruff check .github/scripts` passes; `uv run pytest tests/ci -n 2` passes, one folder at a time for the folders of the listed code.",
    "interface": "",
    "wave": 5
  },
  {
    "id": "K72",
    "title": "Harness docstrings: Args, Returns and Raises",
    "agent": "implementer",
    "depends_on": [
      "K69",
      "K17",
      "K22",
      "K28",
      "K29",
      "K30",
      "K31",
      "K32",
      "K33"
    ],
    "files": [
      ".claude/scripts/"
    ],
    "brief": "Complete the docstrings of the listed folders: Every docstring also lists each parameter but self and cls under Args:, has Returns: (or Yields:) when the function returns a value, and Raises: when its own body raises (AGENT.md 'Docstrings and comments', enforced by DocstringCompletenessScanner of K69: `uv run pytest tests/conventions/docstrings/completeness -n 2`). Write what is true of the code; change no code, no behaviour and no printed output. Follow AGENT.md 'Harness code' and 'Docstrings and comments' (types in parentheses, British English). (plan change approved by the person, 2026-12-02)",
    "done_when": "`uv run pytest tests/conventions/docstrings -n 2` lists no offender under .claude/; `uv run ruff check .claude` passes; `uv run pytest tests/harness -n 2` passes, one folder at a time.",
    "interface": "",
    "wave": 5
  },
  {
    "id": "K73",
    "title": "Entity-folder scanner: the unsupported-operations tests and the request and response schemas",
    "agent": "implementer",
    "depends_on": [
      "K55",
      "K56"
    ],
    "files": [
      "tests/conventions/entity_folders/entity_folder_scanner.py",
      "tests/conventions/entity_folders/test_entity_folder_scanner.py",
      "tests/conventions/helpers.py"
    ],
    "brief": "(plan change approved by the person on 2026-12-02, after wave 6) Fix the two rules of EntityFolderScanner (K56, D580: docs/specs/06-decisions/technical/d580-one-folder-per-entity.md) that make K57 and K58 unable to pass, test first in test_entity_folder_scanner.py: (1) test_unsupported_operations.py is the file name AGENT.md and EntityWiringScanner.UNSUPPORTED_TESTS require in every service and repository test folder (D578, docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md), so add it to EXEMPT_FILES; (2) in erp_models, schema/requests/ and schema/responses/ are kind folders (AGENT.md, Models library), so the entity is the folder below them (paid_calls, settlements, budget_checks, health_statuses, problems, reservations), never 'request' or 'response'. (3) In tests/conventions/helpers.py, ENTITY_NAMED_FILES names backend/devops/src/erp_devops/models/requests/bug_or_feature_request.py and backend/devops/tests/models/requests/test_bug_or_feature_request.py: K57 moves them to models/bug_or_feature_requests/bug_or_feature_request.py and tests/models/bug_or_feature_requests/test_bug_or_feature_request.py, so name the new paths. The run's fix round wrote most of this already, refused because it touched K55's test file: start from `git apply $(git rev-parse --git-common-dir)/erp/T1.44/refused/002-FIX-K56_K19.patch` (and 001 if 002 lacks a part), then check every change. Nothing else of a file changes. Interface: No new module and no new public name: EntityFolderScanner (tests/conventions/entity_folders/entity_folder_scanner.py) keeps its public methods mixed_entity_folders() and stale_no_entity_folders() and their signatures; only its rules change: test_unsupported_operations.py is one of EXEMPT_FILES, and schema/requests and schema/responses of erp_models are kind folders, so the entity is the folder below them.",
    "done_when": "`uv run pytest tests/conventions/entity_folders/test_entity_folder_scanner.py -n 2` passes with a case for each of the three fixes; `uv run ruff check tests/conventions` passes.",
    "interface": "No new module and no new public name: EntityFolderScanner (tests/conventions/entity_folders/entity_folder_scanner.py) keeps its public methods mixed_entity_folders() and stale_no_entity_folders() and their signatures; only its rules change: test_unsupported_operations.py is one of EXEMPT_FILES, and schema/requests and schema/responses of erp_models are kind folders, so the entity is the folder below them.",
    "wave": 6
  },
  {
    "id": "K57",
    "title": "devops: one folder per entity (D580)",
    "agent": "implementer",
    "depends_on": [
      "K27",
      "K40",
      "K48",
      "K56",
      "K65",
      "K66",
      "K67",
      "K73"
    ],
    "files": [
      "backend/devops/src/erp_devops/",
      "backend/devops/tests/",
      "docs/tickets/T1.44/tests-evidences/folders-devops.yaml"
    ],
    "brief": "Apply D580 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md) to backend/devops: every file of src/ and tests/ that EntityFolderScanner (K56) reports moves into the folder of its entity, a domain folder that mixes entities split into sibling folders named after each entity (plural, snake_case), each test file and test folder following its source; nothing else of a file changes. 1. Write {yaml} in the format of ModuleMovePlanReader (`moves:` then `{from: <path>, to: <path>}`, paths from the root, folders allowed). 2. T1.44 has removed the codemod from the tree: run it from its copy on develop, outside the repository, without restoring it: `git archive origin/develop .claude/scripts | tar -x -C <a scratch folder>`, then `python3 <scratch>/.claude/scripts/layout/move_modules.py <repo>/{yaml} --root <repo> --check`, then without --check. It moves the files and rewrites every import. 3. Check with grep that no import, `tests.` helper import or string path still names an old module, and fix what the codemod missed in your folders. A change the codemod makes outside your files is reverted and listed in your result with the rewrite it needs, for the owner of that file. A path listed in tests/conventions/helpers.py (NO_ENTITY_FOLDERS, the entity-named files of D579) that moves goes in your result for K56's owner. Remove the scratch folder at the end (TKT-27). (plan change approved by the person, 2026-12-02) Also (plan change approved by the person on 2026-12-02, after wave 4): besides the moves, rename what tests/conventions/entity_folders/ reports as a class that does not name its folder's entity, with every caller in backend/devops: AgentRightRepository becomes DevopsAgentRightRepository and AgentRunRepository becomes DevopsAgentRunRepository, their SE...StorageError families take the same entity name and their exceptions files are named after the family (devops_agent_right_storage_errors.py, devops_agent_run_storage_errors.py), and storage/budgets/ is split into budget_notice/ and request_budget/ with its tests and exceptions. Nothing else of a file changes. Also (plan change approved by the person on 2026-12-02, after wave 5): finish the copy's storage for D578 and the entities conventions: CopyRepository has five public methods beyond the five operations (profile, snapshot, saved_copy, append_read, reads), called by service/copies/copy_refresh_job.py and copy_read.py. Move the live company source and the audit reads to their own repositories, each in the folder of its entity, with its models in erp_devops/models/ (the devops service keeps its own models, a full folder getting a sub-folder), its exceptions, its parametrised test_unsupported_operations.py and its Notes:; make saved_copy the body of CopyRepository.read; make CopyReadService.read the async get, and update its callers in api/mcp/copy_mcp_server.py and the tests; keep the behaviour, audits included. Then `uv run pytest tests/conventions/entities -n 2` reports nothing under backend/devops. Interface: CopyRepository (the copy's storage) keeps only the five D578 operations async create/read/update/delete/list as its public methods; the live company source (profile, snapshot) and the copy's audit reads (append_read, reads) move to repositories named after their entity, one folder each under storage/ (D580), built on BaseRepository with the five operations; CopyReadService.read becomes async get(run_id, tool, company_id, page=None) -> JsonValue, and api/mcp/copy_mcp_server.py awaits it; CopyRefreshJob keeps its public name and signature. Also (plan change approved by the person on 2026-12-02, after wave 6): your earlier hand-off is saved: start with `git apply $(git rev-parse --git-common-dir)/erp/T1.44/pending/K57.patch` in your worktree when its changes are not in your start tree, and do not redo that work. Then (a) rename the model classes so that each SEInvalid<Model>Exception sits in the exceptions file of its model (AGENT.md, File shape and Exceptions; tests/conventions/shapes misplaced_exceptions lists 41 today): AgentRead, AgentRight, AgentRun and AgentWrite (erp_devops/models/devops_agent_reads|rights|runs|writes/) become DevopsAgentRead, DevopsAgentRight, DevopsAgentRun and DevopsAgentWrite, with every caller in backend/devops. Their SEInvalidAgent...Exception families take the same names, the OpenAPI snapshot backend/devops/tests/api/openapi_before.json takes the new component names (regenerated from app.openapi() with json.dumps(..., sort_keys=True, indent=2), nothing else changed), and frontend/ is not changed (its TypeScript names are its own). (b) K73 fixes the scanner and tests/conventions/helpers.py before you: do not change tests/conventions/. Interface: CopyRepository (the copy's storage) keeps only the five D578 operations async create/read/update/delete/list as its public methods; the live company source (profile, snapshot) and the copy's audit reads (append_read, reads) move to repositories named after their entity, one folder each under storage/ (D580), built on BaseRepository with the five operations; CopyReadService.read becomes async get(run_id, tool, company_id, page=None) -> JsonValue, and api/mcp/copy_mcp_server.py awaits it; CopyRefreshJob keeps its public name and signature. AgentRead, AgentRight, AgentRun and AgentWrite (erp_devops/models/devops_agent_reads|rights|runs|writes/) become DevopsAgentRead, DevopsAgentRight, DevopsAgentRun and DevopsAgentWrite, with every caller in backend/devops. Plan change after wave 7 (approved by the person, 2026-12-02): the work of this brief is done and saved in `$(git rev-parse --git-common-dir)/erp/T1.44/pending/K57.patch` (made without backend/devops/README.md). Start from `git apply` of that patch in your worktree, run the checks of done_when, and hand it off again; do not redo the work. Never touch backend/devops/README.md or backend/devops/.graphify/ (K44's). AuditService, BudgetService, CopyReadService, CostService, DevopsAgentRightsService, DevopsAgentRunService and RunAdmissionService off BaseService, and the methods of BudgetNoticeRepository (add, newest), RequestBudgetRepository (save, latest, history) and DevopsAgentRunRepository (list_all) beyond the five operations, are K74's: leave them and do not list them in blocked_by.",
    "done_when": "`uv run pytest tests/conventions/entity_folders -n 2` lists no offender under backend/devops, and `uv run pytest tests/conventions/entities -n 2` none but those K74 owns (the services off BaseService and the repository methods beyond the five operations); `uv run pytest tests/conventions/shapes -n 2` lists no misplaced exception under backend/devops; `uv run --package devops pytest backend/devops/tests -n 2` passes; `uv run mypy backend/devops/src` and `uv run ruff check backend/devops` pass; the codemod run again with --check exits 0.",
    "interface": "CopyRepository (the copy's storage) keeps only the five D578 operations async create/read/update/delete/list as its public methods; the live company source (profile, snapshot) and the copy's audit reads (append_read, reads) move to repositories named after their entity, one folder each under storage/ (D580), built on BaseRepository with the five operations; CopyReadService.read becomes async get(run_id, tool, company_id, page=None) -> JsonValue, and api/mcp/copy_mcp_server.py awaits it; CopyRefreshJob keeps its public name and signature. AgentRead, AgentRight, AgentRun and AgentWrite (erp_devops/models/devops_agent_reads|rights|runs|writes/) become DevopsAgentRead, DevopsAgentRight, DevopsAgentRun and DevopsAgentWrite, with every caller in backend/devops.",
    "wave": 7
  },
  {
    "id": "K74",
    "title": "devops: the last services on BaseService and repositories on the five operations (D578)",
    "agent": "implementer",
    "depends_on": [
      "K57"
    ],
    "files": [
      "backend/devops/src/erp_devops/",
      "backend/devops/tests/"
    ],
    "brief": "Plan change after wave 7 (approved by the person, 2026-12-02). Finish D578 in backend/devops (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md; acceptance criterion 19 of docs/tickets/T1.44/TICKET.md: devops is judged by the layer rules of tests/conventions/entities and passes), as AGENT.md, 'Layout', describes every service and repository. `uv run pytest tests/conventions/entities -n 2` reports, after K57: (1) classes_off_their_base: AuditService (service/audit/audit.py), BudgetService (service/budget/budget.py), CopyReadService (service/copy_read/copy_read.py), CostService (service/cost/cost.py), DevopsAgentRightsService (service/devops_agent_rights/devops_agent_rights.py), DevopsAgentRunService (service/devops_agent_run/devops_agent_run.py) and RunAdmissionService (service/run_admission/run_admission.py) do not extend BaseService of erp_devops (the closed edition's own copy, erp_devops/entities, D578 and D388). (2) repositories_with_other_public_methods: BudgetNoticeRepository (storage/budget_notice/budget_notice.py: add, newest), RequestBudgetRepository (storage/request_budget/request_budget.py: save, latest, history) and DevopsAgentRunRepository (storage/devops_agent_run/devops_agent_run.py: list_all). Do: each service extends BaseService (directly, or through a base of erp_devops that does) with the five async operations create, get, update, delete and list, an operation the entity does not support written `raise self._unsupported(\"<operation>\")`; each repository keeps only create, read, update, delete and list as public methods, each extra method folded into the operation that does the same thing (add into create, save into create or update, newest and latest into read, history and list_all into list, with the query a model of erp_devops/models), an operation it does not support written `raise self._unsupported(\"<operation>\")`; every caller in backend/devops (services, routers of api/, jobs, tests) moves to the operation; each service's and repository's Notes: list its commands and its unsupported operations; each gets its parametrised test_unsupported_operations.py beside its tests (the shape of the devops ones K40 wrote). The behaviour of every endpoint stays the same and its tests keep passing. If a class already extends a base that derives from BaseService (AuditingService) and the scanner still reports it, report it in blocked_by for tests/conventions' owner; never work around it. Never touch tests/conventions/, backend/devops/README.md or backend/devops/.graphify/. Interface: No new public module but the query models and test files the conversion needs: AuditService, BudgetService, CopyReadService, CostService, DevopsAgentRightsService, DevopsAgentRunService and RunAdmissionService extend BaseService of erp_devops with async create, get, update, delete and list (CopyReadService.get(run_id, tool, company_id, page=None) -> JsonValue keeps its signature); BudgetNoticeRepository, RequestBudgetRepository and DevopsAgentRunRepository have only async create, read, update, delete and list as public methods; every class keeps its name and module path.",
    "done_when": "`uv run pytest tests/conventions -n 2` lists no offender under backend/devops; `uv run --package devops pytest backend/devops/tests -n 2` passes; `uv run mypy backend/devops/src` and `uv run ruff check backend/devops` pass.",
    "interface": "No new public module but the query models and test files the conversion needs: AuditService, BudgetService, CopyReadService, CostService, DevopsAgentRightsService, DevopsAgentRunService and RunAdmissionService extend BaseService of erp_devops with async create, get, update, delete and list (CopyReadService.get(run_id, tool, company_id, page=None) -> JsonValue keeps its signature); BudgetNoticeRepository, RequestBudgetRepository and DevopsAgentRunRepository have only async create, read, update, delete and list as public methods; every class keeps its name and module path.",
    "wave": 8
  },
  {
    "id": "K58",
    "title": "erp_models: one folder per entity (D580), imports rewritten in every importer",
    "agent": "implementer",
    "depends_on": [
      "K34",
      "K41",
      "K49",
      "K56",
      "K73"
    ],
    "files": [
      "backend/models/src/",
      "backend/models/tests/",
      "backend/platform/",
      "backend/shared/",
      "sdk/",
      "docs/tickets/T1.44/tests-evidences/folders-models.yaml"
    ],
    "brief": "Apply D580 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md) to backend/models (erp_models): every file of src/ and tests/ that EntityFolderScanner (K56) reports moves into the folder of its entity, a domain folder that mixes entities split into sibling folders named after each entity (plural, snake_case), each test file and test folder following its source; nothing else of a file changes. 1. Write {yaml} in the format of ModuleMovePlanReader (`moves:` then `{from: <path>, to: <path>}`, paths from the root, folders allowed). 2. T1.44 has removed the codemod from the tree: run it from its copy on develop, outside the repository, without restoring it: `git archive origin/develop .claude/scripts | tar -x -C <a scratch folder>`, then `python3 <scratch>/.claude/scripts/layout/move_modules.py <repo>/{yaml} --root <repo> --check`, then without --check. It moves the files and rewrites every import. 3. Check with grep that no import, `tests.` helper import or string path still names an old module, and fix what the codemod missed in your folders. A change the codemod makes outside your files is reverted and listed in your result with the rewrite it needs, for the owner of that file. A path listed in tests/conventions/helpers.py (NO_ENTITY_FOLDERS, the entity-named files of D579) that moves goes in your result for K56's owner. Remove the scratch folder at the end (TKT-27). The importers of erp_models in backend/platform, backend/shared and sdk are your files for the import rewrites only; their own folders move in K59. backend/models/importers.yaml is derived: the integration writes it again. (plan change approved by the person, 2026-12-02) Also (plan change approved by the person on 2026-12-02, after wave 6): your earlier hand-off is saved: start with `git apply $(git rev-parse --git-common-dir)/erp/T1.44/refused/003-K58.patch` (or $(git rev-parse --git-common-dir)/erp/T1.44/pending/K58.patch) in your worktree, then revert its change to backend/models/README.md: no README.md and no .graphify/ is yours, they are K43's, so list the old module paths they still name in your result. K73 fixes the scanner for schema/requests and schema/responses before you: do not change tests/conventions/. Nothing else of a file changes.",
    "done_when": "`uv run pytest tests/conventions/entity_folders -n 2` lists no offender under backend/models; `uv run --package erp-models pytest backend/models/tests -n 2` passes (the package name of backend/models/pyproject.toml); `uv run mypy backend/models/src backend/platform/src backend/shared/*/src sdk/src` passes; the codemod run again with --check exits 0.",
    "interface": "",
    "wave": 7
  },
  {
    "id": "K59",
    "title": "platform, shared libraries and SDK: one folder per entity (D580)",
    "agent": "implementer",
    "depends_on": [
      "K58",
      "K35",
      "K37",
      "K38",
      "K41"
    ],
    "files": [
      "backend/platform/",
      "backend/shared/",
      "sdk/",
      "docs/tickets/T1.44/tests-evidences/folders-open.yaml"
    ],
    "brief": "Apply D580 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md) to backend/platform, every library of backend/shared and sdk: every file of src/ and tests/ that EntityFolderScanner (K56) reports moves into the folder of its entity, a domain folder that mixes entities split into sibling folders named after each entity (plural, snake_case), each test file and test folder following its source; nothing else of a file changes. 1. Write {yaml} in the format of ModuleMovePlanReader (`moves:` then `{from: <path>, to: <path>}`, paths from the root, folders allowed). 2. T1.44 has removed the codemod from the tree: run it from its copy on develop, outside the repository, without restoring it: `git archive origin/develop .claude/scripts | tar -x -C <a scratch folder>`, then `python3 <scratch>/.claude/scripts/layout/move_modules.py <repo>/{yaml} --root <repo> --check`, then without --check. It moves the files and rewrites every import. 3. Check with grep that no import, `tests.` helper import or string path still names an old module, and fix what the codemod missed in your folders. A change the codemod makes outside your files is reverted and listed in your result with the rewrite it needs, for the owner of that file. A path listed in tests/conventions/helpers.py (NO_ENTITY_FOLDERS, the entity-named files of D579) that moves goes in your result for K56's owner. Remove the scratch folder at the end (TKT-27). (plan change approved by the person, 2026-12-02)",
    "done_when": "`uv run pytest tests/conventions/entity_folders -n 2` lists no offender at all; each package of backend/platform, backend/shared and sdk passes its pytest from its own tests/ folder, one at a time; `uv run mypy backend/platform/src backend/shared/*/src sdk/src` passes; the codemod run again with --check exits 0.",
    "interface": "",
    "wave": 8
  },
  {
    "id": "K36",
    "title": "Rewrite the documents of the done tickets",
    "agent": "implementer",
    "depends_on": [
      "K22",
      "K48",
      "K49",
      "K57",
      "K58",
      "K59",
      "K60",
      "K61",
      "K74"
    ],
    "files": [
      "docs/tickets/T1.44/tests-evidences/retired-paths.yaml",
      "docs/tickets/"
    ],
    "brief": "Run the rewrite (acceptance criteria 3 and 23 of docs/tickets/T1.44/TICKET.md). The sources are D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md, 'Consequences': T1.44 rewrites the documents of the done tickets, so that their check scripts still print nothing) and D579 (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md: the renamed paths are moved paths, rewritten like the others).\n(1) Write docs/tickets/T1.44/tests-evidences/retired-paths.yaml, the `moves:` mapping, old to new, of every file path and dotted module that was moved:\n- by T1.38 and T1.40 to T1.43, read from git (`git log --diff-filter=R -M --name-status` over their commits on origin/develop, and the dotted names derived from those paths);\n- by K48 and K49, read from docs/tickets/T1.44/tests-evidences/renames-devops.yaml and renames-open.yaml, each file and folder path with its dotted module and its `tests.` module.\nRetiredLines already handles the move of the services folder `backend/services/<service>` (now `backend/<service>`).\n(2) List the done tickets: every folder of docs/tickets/ but T1.44 and the open tickets that `python3 .claude/scripts/tickets/tickets.py list` prints.\n(3) Run `python3 .claude/scripts/layout/rewrite_ticket_documents.py --moves docs/tickets/T1.44/tests-evidences/retired-paths.yaml --ticket <ID> ...` over them.\nChange only the documents of done tickets, never those of an open ticket. A link to a file deleted since, rather than moved, is left as it is: list each one you meet in your result. The moves of D580 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md) are moved paths too (plan change approved by the person, 2026-12-02): add those of docs/tickets/T1.44/tests-evidences/folders-devops.yaml, folders-models.yaml, folders-open.yaml, folders-frontend-devops.yaml and folders-frontend-backoffice.yaml to retired-paths.yaml (file and folder paths, and for Python their dotted modules and `tests.` modules).",
    "done_when": "the command run again with --check exits 0; `python3 .claude/scripts/tickets/ticket_refs.py check`, `python3 .claude/skills/ticket/scripts/check_ticket.py` and `python3 .claude/scripts/tickets/ticket_tree.py docs` print nothing on every done ticket; `uv run pytest tests/layout/test_repository_paths.py -n 2` passes.",
    "interface": "",
    "wave": 9
  },
  {
    "id": "K43",
    "title": "READMEs of erp-models, config, context, country-rules, entities, lifecycle",
    "agent": "doc-writer",
    "depends_on": [
      "K34",
      "K37",
      "K41",
      "K58",
      "K59"
    ],
    "files": [
      "backend/models/README.md",
      "backend/models/.graphify/",
      "backend/shared/config/README.md",
      "backend/shared/config/.graphify/",
      "backend/shared/context/README.md",
      "backend/shared/context/.graphify/",
      "backend/shared/country-rules/README.md",
      "backend/shared/country-rules/.graphify/",
      "backend/shared/entities/README.md",
      "backend/shared/entities/.graphify/",
      "backend/shared/lifecycle/README.md",
      "backend/shared/lifecycle/.graphify/"
    ],
    "brief": "Update the READMEs of the listed packages and redraw their graphs (TKT-29, the `readme` skill; acceptance criteria 5 and 24 of docs/tickets/T1.44/TICKET.md). Every file and module path follows the D579 renames (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; docs/tickets/T1.44/tests-evidences/renames-open.yaml): for example erp_entities/service/base.py, erp_context/api/problems/problem.py, erp_context/service/rights/rights.py. The structure trees, the 'How it works' steps and their links follow. Business logic: the D578 shape of the bases (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md), the typing of D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md) and the docstrings of D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), where they apply. Redraw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`. backend/README.md and backend/shared/README.md are container folders: integrate redraws them, so leave them alone. Every path also follows the moves of D580 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md; docs/tickets/T1.44/tests-evidences/folders-models.yaml and folders-open.yaml) (plan change approved by the person, 2026-12-02). Also (plan change approved by the person on 2026-12-02, after wave 6): K58 moved erp_models by entity (D580); the READMEs name the new modules, among them erp_models.events.usage_events.usage_event, erp_models.errors.error_catalogs.error_catalog, erp_models.errors.error_code_entries.error_code_entry, erp_models.schema.requests.paid_calls.paid_call, erp_models.money.money.money.Money, erp_models.money.money.exceptions, erp_models.configuration.config_sections.exceptions and erp_models.paging.cursor_pages.cursor_page; take the full list from K58's result and docs/tickets/T1.44/tests-evidences/folders-models.yaml.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder <folder>` prints nothing for backend/models, backend/shared/config, backend/shared/context, backend/shared/country-rules, backend/shared/entities and backend/shared/lifecycle.",
    "interface": "",
    "wave": 9
  },
  {
    "id": "K44",
    "title": "READMEs of devops and platform",
    "agent": "doc-writer",
    "depends_on": [
      "K27",
      "K40",
      "K35",
      "K41",
      "K57",
      "K59",
      "K65",
      "K66",
      "K67",
      "K74"
    ],
    "files": [
      "backend/devops/README.md",
      "backend/devops/.graphify/",
      "backend/platform/README.md",
      "backend/platform/.graphify/"
    ],
    "brief": "Update the READMEs of backend/devops and backend/platform and redraw their graphs (TKT-29, the `readme` skill; acceptance criteria 5 and 24 of docs/tickets/T1.44/TICKET.md). Every file and module path follows the D579 renames (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; docs/tickets/T1.44/tests-evidences/renames-devops.yaml and renames-open.yaml): service/<entity>/<entity>.py, storage/<entity>/<entity>.py, erp_devops/entities/services/base.py and erp_devops/entities/repositories/base.py. The structure trees and the 'How it works' links follow. Business logic: the async endpoints and \\f docstrings of D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), the D578 shape (docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md) with each edition's own 405 handler, and the typing of D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md). Redraw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`. backend/README.md is a container README: leave it to integrate. Every path also follows the moves of D580 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md; docs/tickets/T1.44/tests-evidences/folders-devops.yaml and folders-open.yaml) (plan change approved by the person, 2026-12-02).",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/devops` and `python3 .claude/scripts/docs/readmes.py check --folder backend/platform` print nothing.",
    "interface": "",
    "wave": 9
  },
  {
    "id": "K45",
    "title": "READMEs of logging, metering, outbox, testing and the SDK",
    "agent": "doc-writer",
    "depends_on": [
      "K38",
      "K41",
      "K59"
    ],
    "files": [
      "backend/shared/logging/README.md",
      "backend/shared/logging/.graphify/",
      "backend/shared/metering/README.md",
      "backend/shared/metering/.graphify/",
      "backend/shared/outbox/README.md",
      "backend/shared/outbox/.graphify/",
      "backend/shared/testing/README.md",
      "backend/shared/testing/.graphify/",
      "sdk/README.md",
      "sdk/.graphify/"
    ],
    "brief": "Update the READMEs of the listed packages and redraw their graphs (TKT-29, the `readme` skill; acceptance criteria 5 and 24 of docs/tickets/T1.44/TICKET.md). Every file and module path follows the D579 renames (docs/specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md; docs/tickets/T1.44/tests-evidences/renames-open.yaml): erp_outbox/storage/outbox.py, erp_outbox/storage/sqlite/sqlite_outbox.py, erp_metering/storage/servers/metering_server.py. The structure trees and the 'How it works' links follow. Business logic: the typing of D577 (docs/specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md) and the docstrings of D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), where they apply. Redraw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`. Every path also follows the moves of D580 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md; docs/tickets/T1.44/tests-evidences/folders-open.yaml) (plan change approved by the person, 2026-12-02).",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder <folder>` prints nothing for backend/shared/logging, backend/shared/metering, backend/shared/outbox, backend/shared/testing and sdk.",
    "interface": "",
    "wave": 9
  },
  {
    "id": "K75",
    "title": "Dead-path scanner: skip downloaded Terraform providers, keep T1.44's own record of the move",
    "agent": "implementer",
    "depends_on": [
      "K36",
      "K72"
    ],
    "files": [
      ".claude/scripts/erp_harness/layout/paths/repository_paths.py",
      "tests/layout/test_repository_paths.py"
    ],
    "brief": "Plan change after wave 9 (approved by the person, 2026-12-03). `uv run pytest tests/layout/test_repository_paths.py -n 2` (test_the_repository_names_no_dead_path) reports, in a local checkout: (1) 5 links in the READMEs of the Terraform providers that `terraform init` downloads under infra/terraform/**/.terraform/ (git-ignored by infra/terraform/.gitignore, third-party, never in CI); (2) 4 lines of T1.44's own documents that name the services folder D576 retired (RetiredLines.RETIRED_PATHS of retired_lines.py): docs/tickets/T1.44/TICKET.md:65, PROGRESS.md:46 (an event row, written only by progress.py event, TKT-10) and tests-evidences/planner-facts.md:9 and :20. T1.44 is the ticket that makes the move (D576), so its folder records it, as the D576 page does. Do, in RepositoryPaths: add \".terraform\" to SKIPPED_PARTS (never entered, as node_modules); add \"docs/tickets/T1.44/\" to RETIRED_KEPT, with its Attributes: line saying why, and let an entry ending in \"/\" keep every file below that folder; nothing else changes. Tests first, in tests/layout/test_repository_paths.py, beside the node_modules and D576 ones: a dead link in a README under a .terraform folder is not reported; a line of docs/tickets/T1.44/PROGRESS.md naming that retired path is not reported; the same line in another ticket's document still is. Follow AGENT.md 'Harness code' and 'Docstrings and comments'. Interface: RepositoryPaths of erp_harness.layout.paths.repository_paths keeps its name, module path and public methods; SKIPPED_PARTS also holds \".terraform\"; RETIRED_KEPT also holds \"docs/tickets/T1.44/\", and an entry ending in \"/\" keeps every file below that folder.",
    "done_when": "`uv run pytest tests/layout/test_repository_paths.py -n 2` passes but for test_the_repository_names_no_dead_path, which reports none of the 9 problems above; `uv run ruff check .claude/scripts/erp_harness/layout tests/layout` passes; `uv run pytest tests/conventions -n 2` lists no offender in these two files.",
    "interface": "RepositoryPaths of erp_harness.layout.paths.repository_paths keeps its name, module path and public methods; SKIPPED_PARTS also holds \".terraform\"; RETIRED_KEPT also holds \"docs/tickets/T1.44/\", and an entry ending in \"/\" keeps every file below that folder.",
    "wave": 10
  },
  {
    "id": "K63",
    "title": "Design pages after the D580 moves",
    "agent": "doc-writer",
    "depends_on": [
      "K20",
      "K57",
      "K59",
      "K60",
      "K61",
      "K74",
      "K44",
      "K36",
      "K75"
    ],
    "files": [
      "docs/technical/architecture/service-and-repository-layers.md",
      "docs/technical/architecture/repository-layout.md",
      "docs/technical/architecture/backend.md",
      "docs/technical/data/data-model.md",
      "backend/devops/README.md",
      "backend/platform/README.md",
      "packs/countries/README.md",
      "docs/technical/architecture/frontend.md"
    ],
    "brief": "Bring the four design pages K20 updated to D580 (docs/specs/06-decisions/technical/d580-one-folder-per-entity.md): every file or folder path they name follows the moves of docs/tickets/T1.44/tests-evidences/folders-devops.yaml, folders-models.yaml, folders-open.yaml, folders-frontend-devops.yaml and folders-frontend-backoffice.yaml, and docs/technical/architecture/repository-layout.md states the one-folder-per-entity rule of the back end and the front ends, with the tests that enforce it. Keep K20's changes. (plan change approved by the person, 2026-12-02) Plan change after wave 9 (approved by the person, 2026-12-03): the test scans the whole repository; after K75 the only problems left are 10 links to files D580 moved, which this task also fixes, each to the file's path on disk (find it with `git ls-files`; never invent one, and drop a link whose file is gone): backend/devops/README.md (src/erp_devops/api/v1/runs/devops_agent_run_router.py, src/erp_devops/models/runs/devops_agent_run.py, src/erp_devops/models/rights/devops_agent_right.py), backend/platform/README.md (../models/src/erp_models/configuration/platform_config.py, ../models/src/erp_models/schema/responses/health/health_status.py, ../models/src/erp_models/schema/responses/problems/problem_details.py), packs/countries/README.md (../../backend/shared/country-rules/src/erp_country_rules/storage/packs/country_pack_repository.py, ../../backend/shared/country-rules/src/erp_country_rules/service/rules/country_rules.py) and docs/technical/architecture/frontend.md (../../../frontend/backoffice/tests/api/platformClient.test.ts, ../../../frontend/backoffice/src/stores/errors.ts). Change only those links in those four files; never touch a .graphify/ folder.",
    "done_when": "`uv run pytest tests/layout/test_repository_paths.py -n 2` passes, test_the_repository_names_no_dead_path included.",
    "interface": "",
    "wave": 11
  },
  {
    "id": "K76",
    "title": "Devops exceptions packages export their exceptions, and devops imports sit under their own group",
    "agent": "implementer",
    "depends_on": [
      "K44",
      "K74"
    ],
    "files": [
      "backend/devops/src/erp_devops/",
      "backend/devops/tests/models/triage/test_triage.py"
    ],
    "brief": "Plan change after verify (approved by the person, 2026-12-03). `uv run pytest tests/conventions/exceptions/test_exception_conventions.py` (test_every_exceptions_package_exports_its_exceptions_in_a_sorted_all) lists 66 exceptions packages of backend/devops/src/erp_devops whose `__init__.py` is empty or incomplete since the D580 split, among them models/budgets_configs/exceptions/__init__.py, models/reads/exceptions/__init__.py (line 83, eight names missing), service/budget/exceptions/__init__.py and storage/config/exceptions/__init__.py. Give each one the re-exports of its grouped files and a sorted `__all__`, as AGENT.md 'Exceptions' says. `uv run pytest tests/conventions/imports/test_import_groups.py` also lists imports under the comment of another group in these files of backend/devops: api/dependencies.py, api/exception_handlers/problem_handler.py, api/v1/budgets/budgets_router.py, api/v1/costs/costs_router.py, api/v1/quality/quality_router.py, lifecycle/factories/copy_refresh_job_factory.py, lifecycle/jobs/copy_refresh_job.py, models/bug_or_feature_requests/bug_or_feature_request.py, models/devops_agent_reads/devops_agent_read.py, models/intake/intake_submission.py, models/kpi_figures/kpi_figure.py, models/masked_screenshots/masked_screenshot.py, models/request_costs/request_costs.py, models/request_costs_pages/request_costs_page.py, models/triage/triage.py, models/triage_targets_configs/triage_targets_config.py, quality/evaluation_set_builder.py, quality/kpi_calculator.py, service/audit/audit.py, service/devops_agent_rights/devops_agent_rights.py, service/devops_agent_run/devops_agent_run.py, wiring/copy_services.py, and tests/models/triage/test_triage.py. Move each import under its own group comment (AGENT.md 'Imports': a workspace package erp_* is first-party). No behaviour changes. Follow AGENT.md and AGENT.md 'Harness code' where it applies; touch only the files of this task, and report any other file in blocked_by. Interface: No public name changes: every exception stays importable from its exceptions package, now through a sorted `__all__`.",
    "done_when": "`uv run pytest tests/conventions/exceptions tests/conventions/imports -n 2` lists no offender under backend/devops; `uv run --package erp-devops pytest backend/devops/tests -n 2` passes; `uv run ruff check backend/devops` passes.",
    "interface": "No public name changes: every exception stays importable from its exceptions package, now through a sorted `__all__`.",
    "wave": 12
  },
  {
    "id": "K77",
    "title": "Runnable and AsyncRunnable share a base class",
    "agent": "implementer",
    "depends_on": [
      "K37",
      "K59"
    ],
    "files": [
      "backend/shared/lifecycle/src/erp_lifecycle/runnables/",
      "backend/shared/lifecycle/tests/",
      "backend/shared/lifecycle/README.md",
      "backend/shared/lifecycle/.graphify/"
    ],
    "brief": "Plan change after verify (approved by the person, 2026-12-03). Corrected after its first try (approved by the person, 2026-12-03): **BaseService and BaseRepository of erp_entities keep no `__init__`**, as D578 rules (\"A base has no `__init__`\"), and tests/conventions/entities/wiring enforces; K83 fixes the logger convention test instead. Do not touch backend/shared/entities. `uv run pytest tests/conventions/shared_names/test_shared_names.py`: Runnable and AsyncRunnable of erp_lifecycle/runnables share initialize, run, close and execute but no base class, which AGENT.md 'File shape' requires ('Classes of one layer that share a public method name share a base class'); T1.44 removed the exemption that hid it. Add one abstract base class both subclass, in erp_lifecycle/runnables/ (the folder is about no entity, so the file may be base_runnable.py); it may hold only the logger constructor, since a sync and an async method cannot override each other under mypy; record its name as an assumption. Neither class changes its public methods or signatures. Tests first: a test that Runnable and AsyncRunnable share the new base. Update the README and redraw the graph (`python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/lifecycle`, TKT-29). Follow AGENT.md and AGENT.md 'Harness code' where it applies; touch only the files of this task, and report any other file in blocked_by. Interface: Runnable and AsyncRunnable keep their names, modules and public methods, and subclass one new abstract base of erp_lifecycle.runnables. BaseService and BaseRepository do not change.",
    "done_when": "`uv run pytest tests/conventions/shared_names -n 2` passes; `uv run --package erp-lifecycle pytest backend/shared/lifecycle/tests -n 2` passes; `uv run mypy backend/shared/lifecycle/src` passes; `python3 .claude/scripts/docs/readmes.py check` prints nothing for backend/shared/lifecycle.",
    "interface": "Runnable and AsyncRunnable keep their names, modules and public methods, and subclass one new abstract base of erp_lifecycle.runnables. BaseService and BaseRepository do not change.",
    "wave": 12
  },
  {
    "id": "K78",
    "title": "Harness and CI scripts: every import under its own group comment",
    "agent": "implementer",
    "depends_on": [
      "K33",
      "K72"
    ],
    "files": [
      ".claude/scripts/erp_harness/",
      ".github/scripts/erp_ci/"
    ],
    "brief": "Plan change after verify (approved by the person, 2026-12-03). `uv run pytest tests/conventions/imports/test_import_groups.py` lists imports under the comment of another group in about 40 files of .claude/scripts/erp_harness (checks/ticket_verifier.py with 17, github/board/board.py with 7, hooks/commands/check_touched_command.py and hooks/touched/touched_checks_runner.py with 8 each, hooks/git_guard/git_guard.py, hooks/role_guard/role_guard.py, hooks/ownership/ownership_guard.py, hooks/touched/selection/, and single lines in github/, team/, tickets/, repair/ and verification/) and of .github/scripts/erp_ci (agent_fix/, bugs/, revisions/, spec_checks/, specs/feature/). Run the test for the full list, and fix every file it lists under .claude/scripts and .github/scripts (about 40 files, not only ticket_verifier.py). Move each import under its own group comment, as AGENT.md 'Imports' says (erp_harness and erp_ci are first-party); after `ruff check --fix`, check that each comment still heads its own group. No behaviour changes. Follow AGENT.md and AGENT.md 'Harness code' where it applies; touch only the files of this task, and report any other file in blocked_by. Interface: No public name or behaviour changes in erp_harness or erp_ci.",
    "done_when": "`uv run pytest tests/conventions/imports -n 2` lists no offender under .claude/scripts or .github/scripts; `uv run ruff check .claude .github` passes.",
    "interface": "No public name or behaviour changes in erp_harness or erp_ci.",
    "wave": 12
  },
  {
    "id": "K79",
    "title": "tests/harness setups follow D576 and the json_types tests no longer clash",
    "agent": "implementer",
    "depends_on": [
      "K39",
      "K72"
    ],
    "files": [
      "tests/harness/"
    ],
    "brief": "Plan change after verify (approved by the person, 2026-12-03). Fix the tests/harness failures T1.44 left, in the tests only, never in .claude/scripts: (1) tests/harness/json_types/test_json_types.py and tests/ci/json_types/test_json_types.py share a basename, so pytest stops on 'import file mismatch' for the whole run; rename the harness one to test_harness_json_types.py (keep tests/ci untouched). (2) The fake services the tests build need a Dockerfile, since BackendLayout finds a service as a backend/<name>/ folder holding one (D576): checks/runs/test_checks_python.py (test_mypy_reads_every_package_source_folder, test_a_shared_change_runs_the_tests_of_every_package), checks/test_checks.py (test_a_missing_module_of_the_project_is_the_code_s_fault_not_the_environment_s, erp_sales.api), checks/failures/test_checks_environment.py, checks/runs/test_checks_harness_python.py (StopIteration). (3) The repositories the tests copy lack the package erp_harness.models ('No module named erp_harness.models' from checks.py): checks/derived/test_checks_derived.py, checks/pre_push/test_checks_reuse.py and test_checks_onto_develop.py (IndexError in verify), checks/moves/test_checks_empty_folders.py and tickets/file_lock/test_tickets_file_lock_derived.py; fix their shared helpers so the copy holds every package the harness imports. (4) guard_ownership/test_guard_ownership.py writes under backend/services/orders/, which no role owns any more: use backend/<service>/ paths. (5) Move the imports listed by `uv run pytest tests/conventions/imports/test_import_groups.py` under tests/harness to their own group. Do not change tests/harness/rules: the budget is met by K82. Run each file one at a time. Follow AGENT.md and AGENT.md 'Harness code' where it applies; touch only the files of this task, and report any other file in blocked_by. Interface: Test files only; tests/harness/json_types/test_json_types.py becomes tests/harness/json_types/test_harness_json_types.py.",
    "done_when": "`uv run pytest tests/harness -n 2` passes but for tests/harness/rules/test_rules_index.py, which K82 fixes; `uv run pytest tests/conventions/imports -n 2` lists no offender under tests/harness; `uv run ruff check tests/harness` passes.",
    "interface": "Test files only; tests/harness/json_types/test_json_types.py becomes tests/harness/json_types/test_harness_json_types.py.",
    "wave": 12
  },
  {
    "id": "K80",
    "title": "Two convention tests follow D580 and D576",
    "agent": "implementer",
    "depends_on": [
      "K12",
      "K06",
      "K44"
    ],
    "files": [
      "tests/conventions/layouts/test_transition_removed.py",
      "tests/conventions/entities/wiring/test_entity_wiring_scanner.py"
    ],
    "brief": "Plan change after verify (approved by the person, 2026-12-03). (1) tests/conventions/layouts/test_transition_removed.py, test_the_entity_named_files_are_the_four_of_d579: its ENTITY_FILES still names backend/devops/src/erp_devops/models/requests/bug_or_feature_request.py and backend/devops/tests/models/requests/test_bug_or_feature_request.py, which D580 moved to models/bug_or_feature_requests/ (as ENTITY_NAMED_FILES of tests/conventions/helpers.py already says): use the new paths. (2) tests/conventions/entities/wiring/test_entity_wiring_scanner.py, test_a_service_of_the_old_layout_is_checked_too: it builds backend/services/stock and expects one offender, but D576 retired that layout and no code reads it any more (CLAUDE.md 'Layout'). Remove that test; keep every other test. Follow AGENT.md and AGENT.md 'Harness code' where it applies; touch only the files of this task, and report any other file in blocked_by. Interface: Test files only.",
    "done_when": "`uv run pytest tests/conventions/layouts tests/conventions/entities -n 2` passes; `uv run ruff check tests/conventions` passes.",
    "interface": "Test files only.",
    "wave": 12
  },
  {
    "id": "K81",
    "title": "Back-office e2e tests read the catalogues where D580 moved them",
    "agent": "frontend-implementer",
    "depends_on": [
      "K61"
    ],
    "files": [
      "frontend/backoffice/e2e/accessibility/keyboard.e2e.ts",
      "frontend/backoffice/e2e/preferences/language.e2e.ts"
    ],
    "brief": "Plan change after verify (approved by the person, 2026-12-03). D580 moved the back-office catalogues to frontend/backoffice/src/locales/shared/en.json and fr.json. Two e2e files still read src/locales/<language>.json, so Playwright fails: keyboard.e2e.ts line 16 (`join(testDir, '..', 'src', 'locales', `${language}.json`)`) and language.e2e.ts lines 16-17 (loadCatalogue, `resolve(process.cwd(), 'src', 'locales', ...)`). Point both at src/locales/shared/<language>.json. Nothing else changes. Follow AGENT.md and AGENT.md 'Harness code' where it applies; touch only the files of this task, and report any other file in blocked_by. Interface: Test files only.",
    "done_when": "`pnpm --filter ./frontend/backoffice run lint` and `run typecheck` pass; `grep -rn \"'locales', \\`\" frontend/backoffice/e2e` names no path outside locales/shared; the back-office Playwright suite no longer fails on en.json or fr.json.",
    "interface": "Test files only.",
    "wave": 12
  },
  {
    "id": "K82",
    "title": "AGENT.md fits the budget of what every session loads",
    "agent": "doc-writer",
    "depends_on": [
      "K23",
      "K62",
      "K63"
    ],
    "files": [
      "AGENT.md",
      "docs/technical/architecture/conventions.md",
      "docs/technical/architecture/README.md",
      "docs/technical/architecture/service-and-repository-layers.md"
    ],
    "brief": "Plan change after verify (approved by the person, 2026-12-03). `uv run pytest tests/harness/rules/test_rules_index.py` (test_what_every_session_loads_stays_under_its_budget) fails: CLAUDE.md, AGENT.md and .claude/rules/tickets.md weigh 54,271 bytes, over ALWAYS_LOADED_BUDGET 48,500 of tests/harness/rules/helpers.py; AGENT.md is 38,913. The person chose to trim AGENT.md and keep the budget. Do: (1) move the list of AGENT.md's section 'Rules a test enforces' (about 5,400 bytes) to a new page docs/technical/architecture/conventions.md, word for word, with its links rewritten for the new folder; keep the heading '## Rules a test enforces' in AGENT.md with one sentence and a link to that page, so every link to #rules-a-test-enforces still works; (2) if still over, move the bullet list under 'One service and one repository per entity' of AGENT.md 'Layout' into docs/technical/architecture/service-and-repository-layers.md, where it is not already, keeping one sentence and the link in AGENT.md; (3) list the new page in docs/technical/architecture/README.md. Change no rule's meaning, and leave CLAUDE.md and .claude/rules/tickets.md alone. Plain British English, no em dashes. Follow AGENT.md and AGENT.md 'Harness code' where it applies; touch only the files of this task, and report any other file in blocked_by. Interface: AGENT.md keeps every section heading; the full list of the rules a test enforces is in docs/technical/architecture/conventions.md.",
    "done_when": "`uv run pytest tests/harness/rules -n 2` passes; every link of the moved text resolves (`python3 .claude/scripts/tickets/ticket_refs.py --ticket T1.44 check` prints nothing).",
    "interface": "AGENT.md keeps every section heading; the full list of the rules a test enforces is in docs/technical/architecture/conventions.md.",
    "wave": 12
  },
  {
    "id": "K83",
    "title": "The logger convention test accepts the D578 bases",
    "agent": "implementer",
    "depends_on": [
      "K51",
      "K16"
    ],
    "files": [
      "tests/conventions/loggers/"
    ],
    "brief": "Plan change after verify (approved by the person, 2026-12-03). `uv run pytest tests/conventions/loggers/test_logger_arguments.py` reports backend/shared/entities/src/erp_entities/service/base.py:14 BaseService and storage/base.py:13 BaseRepository: 'a class that logs without its own __init__ needs a scanned subclass that takes the logger'. D578 rules that these two bases have no `__init__` (each service and repository sets its logger in its own constructor), and tests/conventions/entities/wiring/entity_wiring_scanner.py enforces it (BASE_NAMES, 'must define no constructor'). Their subclasses live in other packages (backend/devops), which LoggerArgumentScanner does not count. Change LoggerArgumentScanner so that a class that logs without its own `__init__` is no breach when a subclass in any scanned package takes the logger, or, if that is not possible, when it is one of the abstract bases of D578; record the choice as a decision. Tests first, in tests/conventions/loggers/: a base without `__init__` whose subclass in another package takes the logger is no breach; a class that logs with no `__init__` and no such subclass still is. Do not change tests/conventions/entities.  Follow AGENT.md and AGENT.md 'Harness code' where it applies; touch only the files of this task, and report any other file in blocked_by. Interface: LoggerArgumentScanner keeps its name, module and public method breaches(); the bases BaseService and BaseRepository of erp_entities, which D578 keeps without an __init__, are no breach.",
    "done_when": "`uv run pytest tests/conventions/loggers tests/conventions/entities -n 2` passes; `uv run ruff check tests/conventions/loggers` passes.",
    "interface": "LoggerArgumentScanner keeps its name, module and public method breaches(); the bases BaseService and BaseRepository of erp_entities, which D578 keeps without an __init__, are no breach.",
    "wave": 12
  }
]
```

</details>
