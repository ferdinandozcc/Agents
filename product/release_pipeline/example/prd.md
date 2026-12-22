# PRD: saved carts

Northwind Outdoor is a fictional online shop, and this PRD was written for this repo as an example. No real company,
customer or figure is in it.

## Problem

Shoppers who fill a cart on their phone and want to finish on a laptop start again from nothing. Support hears about
it every week.

## Goals

- A shopper can come back to a cart they saved.
- A shopper is not surprised by a price at checkout.

## Requirements

- FR-1: A signed-in shopper can save the current cart and give it a name.
- FR-2: A saved cart is kept for 30 days and then removed.
- FR-3: A saved cart shows a notice when the price of an item in it has changed since it was saved.
- FR-4: Support staff can see a shopper's saved carts, read-only.
- NFR-1: The list of saved carts opens in under 2 seconds for a shopper with 20 saved carts.

## Out of scope

- Sharing a saved cart with another person.
- Saved carts for shoppers who are not signed in.
