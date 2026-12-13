# Guide forms in GoHighLevel

The two bridal guide forms (true-artistry.com/bride-preview and /bride-final-details) send answers to
GoHighLevel, the same way the inquiry form does. Each answer lands on the bride's contact and GHL
emails info@true-artistry.com. Until the forms exist in GHL, the pages keep their current behavior
(the bride's email app opens with her answers).

## 1. Build the two forms

In the True Artistry sub-account: **Sites > Forms > + Add Form > Blank form**. Build one form per table
below, with the questions in this order. Use GHL's standard fields for name, email, phone; for every other
question add a **custom field** (GHL creates it when you add the field) so the answers stay on the contact.

Style tip: in **Styles**, set the font to Inter, the button color to `#DD1D13` with white text and
fully rounded corners, and the field corners to 12px, so it matches the site.

### Form A: "True Artistry Preview Questionnaire"
Submit button: **Send to my artist**. Thank-you message: *Thank you. Your artist will read this before your preview.*

**About you**

| Question | Field type | Required |
| --- | --- | --- |
| Your name | Single-line text | Yes |
| Wedding date | Date | Yes |
| Email | Email | Yes |
| Phone | Phone |  |
| Preview date | Date |  |
| Services at your preview | Single choice: Hair and makeup / Makeup only / Hair only |  |

**The look you love**

| Question | Field type | Required |
| --- | --- | --- |
| Describe your dream look in a few words | Single-line text |  |
| How do you usually wear makeup? | Single choice: Little to none / Natural, every day / Full glam, often / It depends |  |
| Glam level for the wedding | Single choice: Natural, just me glowing / Soft glam / Full glam / Not sure yet, help me decide |  |
| Hair: up, half-up or down? | Single choice: Updo / Half-up / Down / Not sure yet |  |
| Lashes | Single choice: Wispy and natural / Full and fluttery / Dramatic / No strip lashes |  |
| Links to inspiration photos | Multi-line text |  |
| Anything you never want | Multi-line text |  |

**Your skin and hair**

| Question | Field type | Required |
| --- | --- | --- |
| Skin type | Single choice: Dry / Oily / Combination / Normal / Sensitive |  |
| Allergies or sensitivities | Single-line text |  |
| Hair length and texture | Single-line text |  |
| Extensions or clip-ins? | Single choice: No / Yes, I'll bring them / Thinking about it |  |

**Your wedding style**

| Question | Field type | Required |
| --- | --- | --- |
| Dress neckline and style | Single-line text |  |
| Veil, hairpiece or accessories | Single-line text |  |
| Wedding colors and season | Single-line text |  |
| Indoor or outdoor ceremony? | Single choice: Indoor / Outdoor / Both |  |

### Form B: "True Artistry Final Details"
Submit button: **Send my details**. Thank-you message: *Thank you. We have everything we need to build your schedule.*

**The couple**

| Question | Field type | Required |
| --- | --- | --- |
| Bride's name | Single-line text | Yes |
| Partner's name | Single-line text |  |
| Email | Email | Yes |
| Phone | Phone | Yes |
| Wedding date | Date | Yes |

**Where we're getting ready**

| Question | Field type | Required |
| --- | --- | --- |
| Getting-ready location name | Single-line text | Yes |
| Room or suite number | Single-line text |  |
| Getting-ready address | Single-line text | Yes |
| Parking and access notes | Multi-line text |  |
| Day-of contact (not the bride) | Single-line text |  |

**Times**

| Question | Field type | Required |
| --- | --- | --- |
| Photographer arrives | Single-line text (time) |  |
| First look (if any) | Single-line text (time) |  |
| Ceremony starts | Single-line text (time) | Yes |
| Time you need to be dressed | Single-line text (time) |  |
| Ceremony venue | Single-line text |  |
| Reception venue | Single-line text |  |

**Your vendors**

| Question | Field type | Required |
| --- | --- | --- |
| Photographer (name and Instagram) | Single-line text |  |
| Videographer | Single-line text |  |
| Planner or coordinator | Single-line text |  |
| Planner phone | Phone |  |

**Your party**

| Question | Field type | Required |
| --- | --- | --- |
| Number of people for hair | Number |  |
| Number of people for makeup | Number |  |
| Who's getting ready with you? | Multi-line text |  |
| Anyone who needs to be done first or last? | Multi-line text |  |
| Anything else we should know | Multi-line text |  |

## 2. Email the studio on every answer

**Automation > Workflows > + Create Workflow > Start from scratch**
- Trigger: **Form Submitted**, filter *Form is* "True Artistry Preview Questionnaire" (add a second
  trigger for "True Artistry Final Details", or make a second workflow).
- Action: **Send Internal Notification > Email** to `info@true-artistry.com`. Subject:
  `{{contact.name}} sent her preview questionnaire` (or final details). In the body, add each answer
  with the custom-value picker. Optional: a **Add Tag** action (`preview-form-done`, `final-details-done`).
- Save and **Publish**.

## 3. Send the two form IDs

Open each form > **Integrate** > copy the ID at the end of the embed URL
(`.../widget/form/THIS_PART`). Paste them into `GHL_FORMS` in `src/client.py`, run
`python3.12 build.py`, check the pages, and push. The printed/PDF guides keep the paper form.
