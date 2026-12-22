# Backlog: Saved Carts

The PRD's scope is clear, so I didn't need to ask any clarifying questions. Sharing saved carts and saved carts for signed-out shoppers are out of scope, so no story covers them.

## Theme A: Save and return to a cart

### US-1: Save the current cart with a name
**User story:** As a signed-in shopper, I want to save my current cart and give it a name so that I can come back to it later on another device.

**Acceptance criteria**
- Given I am signed in and my cart has at least one item, when I choose "Save cart" and enter a name, then a saved cart with that name and the current items and quantities is created.
- Given I submit the save form with an empty name, when I confirm, then I see a validation message and nothing is saved.
- Given I already have a saved cart with the same name, when I save, then I'm asked to choose a different name. (Overwriting is a product decision to confirm.)
- Given my cart is empty, when I view the cart, then "Save cart" is disabled or hidden.
- Given I am not signed in, when I try to save, then I'm prompted to sign in and my cart is kept through sign-in.

**Estimate:** 5 points
**Dependencies:** None
**Labels:** frontend, backend, API, cart
**Serves:** FR-1

### US-2: View saved carts and reopen one
**User story:** As a signed-in shopper, I want to view my saved carts and reopen one as my active cart so that I can finish my purchase on a different device.

**Acceptance criteria**
- Given I have saved carts, when I open "Saved carts", then I see each one's name, item count and saved date.
- Given I select a saved cart, when I choose "Open", then its items load into my active cart.
- Given my active cart already has items, when I open a saved cart, then I'm asked whether to replace or merge before anything changes.
- Given I have no saved carts, when I open the list, then I see an empty state explaining how to save one.

**Estimate:** 5 points
**Dependencies:** US-1
**Labels:** frontend, backend, API, cart
**Serves:** FR-1

## Theme B: Retention and price trust

### US-3: Remove saved carts after 30 days
**User story:** As a shopper, I want saved carts to be kept for 30 days and then removed so that my list stays current and stale carts don't linger.

**Acceptance criteria**
- Given a cart was saved 29 days ago, when I view my saved carts, then it is still listed.
- Given a cart was saved more than 30 days ago, when the cleanup job runs, then it is permanently removed.
- Given a cart has been removed, when I or support view the list, then it no longer appears.
- Given the cleanup job fails, when it next runs, then it removes all carts past 30 days, including those missed earlier.

**Estimate:** 2 points
**Dependencies:** US-1
**Labels:** backend, data, scheduled-job
**Serves:** FR-2

### US-4: See a notice when an item's price has changed
**User story:** As a shopper, I want to see a notice when the price of an item in a saved cart has changed since I saved it so that I am not surprised by a price at checkout.

**Acceptance criteria**
- Given an item's current price differs from its price when saved, when I view the saved cart, then that item shows a notice with the old and new price.
- Given an item's price is unchanged, when I view the saved cart, then no notice appears for it.
- Given prices changed on some items, when I view the saved cart, then only those items are flagged.
- Given I open a saved cart with a price change, when it loads into my active cart, then the new price is used and the notice stays visible.
- Given a price changed more than once since saving, when I view the cart, then the notice compares the saved price with the current price.

**Estimate:** 5 points
**Dependencies:** US-1, US-2. The saved price per item must be stored at save time.
**Labels:** frontend, backend, API, pricing
**Serves:** FR-3

## Theme C: Support and performance

### US-5: Support staff view a shopper's saved carts (read-only)
**User story:** As a support agent, I want to see a shopper's saved carts in a read-only view so that I can help them with questions without changing their data.

**Acceptance criteria**
- Given I am a support agent looking at a shopper's account, when I open "Saved carts", then I see their saved carts with names, items, and saved dates.
- Given I am viewing a saved cart, then there are no controls to edit, delete, rename or open it as a cart.
- Given I call the write endpoints for saved carts with a support role, then the request is rejected.
- Given I am not a support agent, when I try to reach another shopper's saved carts, then access is denied.

**Estimate:** 5 points
**Dependencies:** US-1
**Labels:** frontend, backend, API, support-tools, permissions
**Serves:** FR-4

### US-6: Fast saved carts list
**User story:** As a signed-in shopper with many saved carts, I want the saved carts list to open quickly so that I can get back to my cart without waiting.

**Acceptance criteria**
- Given I have 20 saved carts, when I open the list, then it is usable in under 2 seconds. Confirm the percentile and test conditions with the team.
- Given a load test with 20 saved carts per shopper, when it runs in CI or pre-release, then it reports against the 2-second threshold.
- Given the list is loading, when it takes longer than expected, then I see a loading indicator rather than a blank page.

**Estimate:** 3 points
**Dependencies:** US-2
**Labels:** backend, performance, NFR
**Serves:** NFR-1

DATA
US-1: FR-1
US-2: FR-1
US-3: FR-2
US-4: FR-3
US-5: FR-4
US-6: NFR-1