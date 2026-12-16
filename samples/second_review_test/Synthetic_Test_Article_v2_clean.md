---
title: Checking Work Order Data Before a Maximo Migration
description: A short synthetic checklist for profiling work order data in Maximo 7.6 before a move to Maximo Application Suite 9.2, written as a test text for the review chain.
slug: checking-work-order-data-before-a-maximo-migration
---
# Checking Work Order Data Before a Maximo Migration

Before any move from Maximo 7.6 to Maximo Application Suite 9.2, profile the work order data you plan to carry over. Count the records by site, status and year, and agree with the business which history is worth keeping.

## Start With Counts

Run simple counts on the WORKORDER table, grouped by SITEID and STATUS. Compare them with the figures the business expects. Large gaps usually point to test data, duplicated sites or records that were never closed.

## Check the Links

Work orders refer to assets, locations, job plans and people. For each reference, count the rows where the target record no longer exists. These orphans either need fixing in the source or a clear rule in the migration mapping.

## Decide What to Archive

Closed work orders older than the retention period often do not need to move. Keep them in a read-only archive and migrate only what the users need day to day.

See also our [data migration services](/data.html).

This article is general information only and does not constitute professional advice. SCAITECHS LTD accepts no responsibility for errors or for decisions taken on the basis of it.
