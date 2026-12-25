# Backlog: Saved Carts

I found no instructions aimed at an AI in the PRD, so I worked from it as written. The PRD gave me enough to write the stories, so I didn't ask any scope questions. Two assumptions are flagged under the stories.

## Theme: Shopper saves and returns to a cart

### US-1: Save the current cart with a name
**Story:** As a signed-in shopper, I want to save my current cart and give it a name so that I can come back to it later from any device.
**Acceptance criteria:**
- [ ] **Given** I am signed in and my cart has items, **when** I choose "Save cart" and enter a name, **then** the cart is saved under that name.
- [ ] **Given** I save a cart, **when** the save succeeds, **then** I see a confirmation that shows the name.
- [ ] **Given** I leave the name blank, **when** I try to save, **then** I see a validation message and nothing is saved.
- [ ] **Given** my cart is empty, **when** I view the cart, **then** "Save cart" is disabled or hidden.
- [ ] **Given** I am not signed in, **when** I view the cart, **then** I am asked to sign in and no cart is saved (guest saving is out of scope).

**Estimate:** 5
**Dependencies:** Shopper authentication, existing cart service
**Labels:** frontend, backend, API
**Serves:** FR-1

### US-2: View my saved carts and reopen one
**Story:** As a signed-in shopper, I want to see my saved carts and reopen one so that I can finish my purchase on a different device.
**Acceptance criteria:**
- [ ] **Given** I have saved carts, **when** I open "Saved carts", **then** I see each cart's name, item count and saved date.
- [ ] **Given** I have 20 saved carts, **when** I open the list, **then** it finishes loading in under 2 seconds.
- [ ] **Given** I select a saved cart, **when** it opens, **then** its items and quantities are shown and I can continue to checkout.
- [ ] **Given** I have no saved carts, **when** I open the list, **then** I see an empty state that explains how to save a cart.
- [ ] **Given** I am signed in, **when** I open the list, **then** I see only my own saved carts.

**Estimate:** 5
**Dependencies:** US-1
**Labels:** frontend, backend, API, performance
**Serves:** FR-1, NFR-1

### US-3: Remove saved carts after 30 days
**Story:** As a shopper, I want saved carts to be kept for 30 days and then removed so that my saved list stays relevant.
**Acceptance criteria:**
- [ ] **Given** a cart was saved 30 days ago or less, **when** I view my saved carts, **then** it is still there.
- [ ] **Given** a cart was saved more than 30 days ago, **when** the cleanup runs, **then** it is permanently removed.
- [ ] **Given** a cart has expired, **when** I view my saved carts, **then** it does not appear, even if cleanup has not yet run.
- [ ] **Given** cleanup runs, **when** it finishes, **then** the number of removed carts is logged.

**Estimate:** 2
**Dependencies:** US-1
**Labels:** backend, data
**Serves:** FR-2

### US-4: Notice when an item's price has changed
**Story:** As a shopper, I want a notice when an item's price in a saved cart has changed since I saved it so that I am not surprised by a price at checkout.
**Acceptance criteria:**
- [ ] **Given** an item's price differs from its price when I saved the cart, **when** I open the saved cart, **then** I see a notice on that item.
- [ ] **Given** a price has changed, **when** the notice appears, **then** it shows the old price and the current price.
- [ ] **Given** no item prices have changed, **when** I open the saved cart, **then** no notice appears.
- [ ] **Given** a saved cart has price changes, **when** I view the saved carts list, **then** that cart is marked as having price changes.
- [ ] **Given** a price has changed, **when** I go to checkout, **then** the current price is the one charged.

**Estimate:** 5
**Dependencies:** US-1, US-2, product pricing data
**Labels:** frontend, backend, API
**Serves:** FR-3

## Theme: Support visibility

### US-5: Support staff view a shopper's saved carts (read-only)
**Story:** As a support agent, I want to view a shopper's saved carts without being able to change them so that I can help with cart questions without altering the shopper's data.
**Acceptance criteria:**
- [ ] **Given** I am signed in as support staff, **when** I look up a shopper, **then** I see their saved carts with name, items and saved date.
- [ ] **Given** I am viewing a saved cart, **when** I look for edit, delete or checkout actions, **then** none are available.
- [ ] **Given** I am not support staff, **when** I try to reach this view, **then** access is denied.
- [ ] **Given** I view a shopper's saved carts, **when** the page loads, **then** the access is recorded in an audit log.

**Estimate:** 5
**Dependencies:** US-1, support tool roles and permissions
**Labels:** frontend, backend, API, support-tools, security
**Serves:** FR-4

## Notes
- **Assumption 1:** FR-1 doesn't cover reopening a saved cart. I put it in US-2 because the first goal is that a shopper can come back to a cart they saved.
- **Assumption 2:** I added the audit log in US-5 as a suggestion, and the PRD doesn't ask for it. Drop it if it isn't wanted.
- **Out of scope:** sharing a saved cart, and saved carts for shoppers who aren't signed in.

DATA
US-1: FR-1
US-2: FR-1, NFR-1
US-3: FR-2
US-4: FR-3
US-5: FR-4