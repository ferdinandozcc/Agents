# Backlog: Saved Carts (Northwind Outdoor)

**Assumptions** (I'd confirm these with the team):
- "Price changed" means the current catalog price differs from the price when the cart was saved.
- A shopper can save more than one cart, and a name is required.
- Out of scope: sharing saved carts, and saved carts for shoppers who aren't signed in.

## Theme A: Saving and returning to a cart

### US-1: Save the current cart with a name
**User story:** As a signed-in shopper, I want to save my current cart and give it a name so that I can come back to it later on another device.
**Acceptance criteria:**
- Given I am signed in and my cart has at least one item, when I choose "Save cart" and enter a name, then a saved cart is created with the items, quantities and item prices as they are now.
- Given I try to save without a name, when I submit, then I see a validation message and no cart is saved.
- Given I am signed in and my cart is empty, when I view the cart, then "Save cart" is disabled or hidden.
- Given I save a cart, when the save succeeds, then I see a confirmation and the cart appears in my saved carts.

**Estimate:** 5 points
**Dependencies:** Sign-in and account service
**Labels:** frontend, backend, API

### US-2: Open a saved cart and continue to checkout
**User story:** As a signed-in shopper, I want to open a saved cart and load it into my active cart so that I can finish checkout on a different device.
**Acceptance criteria:**
- Given I have a saved cart, when I choose "Open" on it, then its items and quantities are loaded into my active cart.
- Given my active cart already has items, when I open a saved cart, then I'm asked whether to replace or merge before anything changes.
- Given an item in the saved cart is no longer available, when I open it, then I'm told which items could not be added.
- Given I have opened a saved cart on a laptop that I saved on my phone, when I go to checkout, then the items are the same.

**Estimate:** 5 points
**Dependencies:** US-1
**Labels:** frontend, backend, API

### US-3: Fast saved-cart list
**User story:** As a signed-in shopper, I want my list of saved carts to open quickly so that I can find the cart I want without waiting.
**Acceptance criteria:**
- Given I have 20 saved carts, when I open the saved carts list, then it is fully displayed in under 2 seconds.
- Given the performance test runs against 20 saved carts, when it measures load time, then it's a repeatable automated check and the story fails if the 2-second target is missed.
- Given I have no saved carts, when I open the list, then I see an empty state that explains how to save one.

**Estimate:** 3 points
**Dependencies:** US-1
**Labels:** backend, frontend, performance, NFR

## Theme B: Keeping saved carts accurate and tidy

### US-4: Remove saved carts after 30 days
**User story:** As a signed-in shopper, I want saved carts to be removed automatically after 30 days so that my saved list doesn't fill up with stale carts.
**Acceptance criteria:**
- Given a cart was saved 30 days ago, when the expiry job runs, then the cart is removed and no longer appears in the shopper's list.
- Given a cart was saved fewer than 30 days ago, when the expiry job runs, then it is kept.
- Given a saved cart has been removed, when anyone tries to open it (including from an old link), then they see a "no longer available" message.
- Given the expiry job runs, when it finishes, then the number of carts removed is logged.

**Estimate:** 2 points
**Dependencies:** US-1
**Labels:** backend, data
**Open question:** Is the 30 days counted from the save date or the last time the cart was opened? I've assumed the save date, as the PRD says.

### US-5: Price-change notice on saved carts
**User story:** As a signed-in shopper, I want to see a notice when the price of an item in a saved cart has changed since I saved it so that I'm not surprised by a price at checkout.
**Acceptance criteria:**
- Given an item's current price differs from its price when I saved the cart, when I view the saved cart, then I see a notice on that item showing the old and new price.
- Given a saved cart has price changes, when I see it in the list, then the cart is marked as having price changes.
- Given no item prices have changed, when I view the saved cart, then no notice appears.
- Given I open a saved cart that has price changes, when it loads into my active cart, then the cart uses current prices and the notice is still visible.
- Given the price service can't be reached, when I view a saved cart, then the cart still displays and a message says prices could not be checked.

**Estimate:** 5 points
**Dependencies:** US-1, US-2, catalog pricing API
**Labels:** frontend, backend, API, UX

## Theme C: Support

### US-6: Read-only view of a shopper's saved carts for support
**User story:** As a support agent, I want to see a shopper's saved carts, read-only, so that I can help them with questions about their carts.
**Acceptance criteria:**
- Given I am a support agent and I look up a shopper, when I open their account, then I see their saved carts with name, items, prices and saved date.
- Given I am viewing a saved cart, when I look for edit, delete or open actions, then none are available.
- Given I am not in a support role, when I try to reach the support view or its API, then access is denied.
- Given I view a shopper's saved carts, when the page loads, then the access is recorded in an audit log.

**Estimate:** 5 points
**Dependencies:** US-1, support tool and role permissions
**Labels:** frontend, backend, API, security

DATA
US-1: FR-1
US-2: FR-1
US-3: NFR-1
US-4: FR-2
US-5: FR-3
US-6: FR-4