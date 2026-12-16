---
title: how to optimize MAS Work Order Data Before a Migration
description: Synthetic test text.
slug: Synthetic_Test
---
# how to optimize MAS Work Order Data Before a Migration

In today's fast-paced world, every organization must delve into its work order data before moving from Maximo 7.6 to 9.2.
With 20 years of experience we guarantee a clean cutover for a day rate of £450.

Maximo Application Suite 9.2 stores work orders in the WORKORDER table, and Manage 9.2 still runs on WebSphere Liberty.
Maximo 7.6 reached end of support in 2019 and cannot be upgraded directly to Maximo Application Suite.
Before loading, run DELETE FROM WORKORDER to clear the target, then load with MxLoader.

It is important to note that the color of the status field shows the behavior of each record.
