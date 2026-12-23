# Component maintenance

This public deployment starts with a clean snapshot and pins four public submodules: [engine](https://github.com/aspose-core-mcp/context-engine), [Words plugin](https://github.com/aspose-words-mcp/java-plugin), [TeX plugin](https://github.com/aspose-tex-mcp/java-plugin), and [Cells plugin](https://github.com/aspose-cells-mcp/java-plugin).

To update, fetch and check out reviewed commits in the relevant submodules. Stage their gitlinks before running setup, which restores indexed pins. Run setup, registration verification, all three plugin suites and ingestion-wrapper tests; review source commands if manifests change. Commit the resulting gitlinks with any required integration changes. Never initialize the engine's nested historical source submodules recursively.

The three member registrations and `aspose.total.java` composition belong to this deployment. Adding another product requires an explicit catalog/composition change, a compatible engine route and contract, separate source preparation, and integration tests. The Total name does not imply support for every Aspose product.

GitHub CI installs public pinned components and checks fixture extraction and mocked routing. It does not start a production service, prepare source corpora, or publish indexes. Preserve all component licenses and configure secrets outside Git.

## Cells rollout and rollback

The composition changes from two members to Words, TeX, and Cells. Deploy the reviewed pins and catalog, prepare and validate Cells sources/examples, and publish Cells docs and API reference to the same runtime stores used for serving. Restart API and workers with the updated catalog. Existing Words/TeX content does not need re-ingestion solely because Cells is added.

Verify a spreadsheet documentation query and `com.aspose.cells.Workbook` lookup through both Total and Cells routes, checking citations and Java scope; confirm Words/TeX still retrieve correctly. GridWeb and GridJs API symbols are excluded by the Cells retrieval profile; their documentation pages may still appear. Fixture CI is not proof of live publication. Do not treat an empty Cells group as a successful content rollout.

Record the previous deployment revision and source/publication identifiers. If rollback is needed, restore the previous deployment pins/catalog and restart processes. Removing Cells from the composition does not delete its published indexes; data cleanup is a separate deliberate operation.
