# AI Flowchart Evaluation: Returning an Online-Store Item

## Exact prompt given to the AI

> "Create a detailed flowchart for the process of returning an item to an online store."

## AI's original response

```mermaid
flowchart TD
    A[Customer decides to return an item] --> B[Open the store website]
    B --> C[Sign in]
    C --> D[Find the order]
    D --> E[Select the item]
    E --> F[Choose a return reason]
    F --> G[Print the shipping label]
    G --> H[Pack and ship the item]
    H --> I[Store receives the item]
    I --> J[Store inspects the item]
    J --> K[Refund the customer]
    K --> L[Send confirmation]
```

## Problems identified

### 1. No eligibility decision or stated policy assumptions

**What was wrong:** The original chart assumes every item can be returned and immediately requests a reason, without checking the return window, return-policy exclusions, final-sale status, or whether the customer is signed into the correct account.

**Why it matters:** The store could give customers an unusable return label for an expired or excluded purchase, waste shipping resources, or wrongly promise a refund. It could also expose order details when account verification is inadequate.

**How I fixed it:** I added a decision diamond for identity and purchase verification, followed by a return-window/eligibility check and a policy-explanation end state for rejected requests.

### 2. No refund method or exchange alternative

**What was wrong:** The original process jumps directly from an inspection to a generic refund and never asks whether the customer wants a refund or replacement. It also does not define whether the refund goes to the original payment method or a store credit.

**Why it matters:** Customers may receive money back in an unexpected form, receive a replacement instead of a refund, or experience a delay while support staff attempt to resolve an ambiguous request.

**How I fixed it:** I added a decision about refund versus exchange and another decision for which refund method to use. The return can then continue to the appropriate fulfillment process.

### 3. No missing, damaged, or carrier-delayed shipment handling

**What was wrong:** The original chart assumes that the customer prints a label and that the store reliably receives the package. It has no connection for carrier scanning failures, lost shipments, or tracking not updating.

**Why it matters:** A package can be lost in transit, causing the customer to lose the item and possibly the refund. The store may also receive a false claim or delay a decision indefinitely.

**How I fixed it:** I added a tracking-status check after shipment and a branch that instructs the customer to contact the carrier or open a lost-package case before refund eligibility is decided.

### 4. No failed inspection or disputed return condition

**What was wrong:** The original chart assumes that inspection always passes. It does not handle missing accessories, signs of use, damage not claimed by the customer, or an item that is not the one purchased.

**Why it matters:** Automatically refunding an item in poor or incorrect condition may cause inventory and financial losses. Customers who believe a rejection is wrong need a review or evidence process.

**Why I fixed it:** I added an inspection-result diamond with branches for accepted return, partial refund, and disputed or rejected return. A rejection includes photo evidence and an appeal option.

### 5. No order-cancellation or restocking edge cases

**What was wrong:** The original chart does not check whether the order is still being processed, whether it was delivered, or whether the item should be canceled instead of returned. It also does not describe restocking fees or whether physical return is required.

**Why it matters:** A customer can try to return an item that has not arrived or has already been canceled. Businesses can incorrectly charge restocking fees or require unnecessary shipment.

**How I fixed it:** I added a delivery-status decision and a separate cancellation branch. A second decision covers whether a restocking fee is applicable, with an estimate shown before confirmation.

## Corrected flowchart

The corrected process contains decision diamonds for verification, eligibility, resolution choice, refund method, return shipment status, inspection result, delivery status, and restocking fees.

```mermaid
flowchart TD
    A[Customer initiates a return] --> B{Is the customer signed in and does the order belong to them?}
    B -- No --> C[Request sign-in or account verification]
    C --> B
    B -- Yes --> D{Is the item within the return window and eligible under policy?}
    D -- No --> E[Explain policy and offer support or appeal]
    D -- Yes --> F{Does the order have a delivered item?}
    F -- No --> G{Was the order canceled or does it only need cancellation?}
    G -- Yes --> H[Cancel the order and stop the shipment if possible]
    G -- No --> I[Do not accept a return; provide missing-delivery options]
    F -- Yes --> J{Does the customer want a refund or exchange?}
    J -- Exchange --> K[Check replacement availability and compatibility]
    K --> L{Is the replacement available?}
    L -- No --> M[Offer refund or wait for restock]
    L -- Yes --> N[Create exchange authorization]
    J -- Refund --> O{Which refund method applies?}
    O -- Original payment method --> P[Select original payment method]
    O -- Store credit --> Q[Select store credit]
    O -- Gift card --> R[Return credit to the gift card]
    P --> S{Is a restocking or handling fee applicable?}
    Q --> S
    R --> S
    S -- Yes --> T[Show fee estimate and require approval]
    T --> U{Does the customer approve?}
    U -- No --> E
    U -- Yes --> V[Generate return authorization and shipping label]
    S -- No --> V
    N --> V
    V --> W[Customer packs and ships the item]
    W --> X{Is carrier tracking confirmed and progressing?}
    X -- No --> Y[Ask customer to contact carrier or open lost-package case]
    Y --> Z{Is a replacement or refund claim approved?}
    Z -- No --> E
    Z -- Yes --> AA[Proceed with approved resolution]
    X -- Yes --> AB{Did the store receive the package?}
    AB -- No --> Y
    AB -- Yes --> AC[Inspect item, serial number, and accessories]
    AC --> AD{Does the item pass inspection?}
    AD -- Pass --> AE[Release approved refund or replacement]
    AD -- Partial condition issue --> AF[Request evidence and offer partial refund or appeal]
    AD -- Fail or wrong item --> AG[Reject return and provide photos plus appeal option]
    AE --> AH[Send status and confirmation]
    AA --> AH
    AF --> AH
    AG --> AH
```

## Overall evaluation

The AI's original answer was useful as a simple happy-path outline, but it was not a reliable return process. It omitted eligibility, account verification, delivery state, resolution choices, lost shipments, inspections, fees, and rejection routes. The corrected version treats the return as a controlled workflow with explicit checks, customer-facing explanations, and multiple valid outcomes rather than assuming every attempt succeeds.