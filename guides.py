"""Guide text. Checked against the linked GOV.UK pages in December 2026."""
GOV = "https://www.gov.uk/"
GUIDES = [
 dict(file="uk-invoice-checklist.html", title="What to put on an invoice: a guide for UK trades",
  desc="What a UK tradesperson's invoice must show, for sole traders, limited companies and VAT-registered businesses.",
  html=f"""<p>Every invoice needs the word “invoice” on it, plus these details:</p>
<ul><li>a unique number</li><li>your business name, address and contact details</li><li>your customer's name and address</li>
<li>a clear description of the work</li><li>the date the work was done (the supply date)</li><li>the invoice date</li><li>the amount for each item, and the total owed</li><li>VAT, if you charge it</li></ul>
<h2>If you're a sole trader</h2><p>Show your own name as well as any business name you use. If you use a business name, include an address where legal documents can be delivered to you.</p>
<h2>If you run a limited company</h2><p>Use the full company name, exactly as it appears on your certificate of incorporation. You don't have to name directors, but if you name one, you must name them all.</p>
<h2>If you're VAT registered</h2><p>A full VAT invoice also needs your VAT number, the quantity, VAT rate and price before VAT for each item, and the total VAT. Your invoice numbers must run in order. For sales of £250 or less including VAT, you can use a simpler invoice.</p>
<h2>If you aren't VAT registered</h2><p>Don't add VAT or show a VAT number.</p>
<h2>Getting paid sooner</h2><p>The law doesn't ask for these, but they help: a due date, your bank details, and a line asking customers to use the invoice number as their payment reference.</p>
<p>Sources: <a href="{GOV}invoicing-and-taking-payment-from-customers/invoices-what-they-must-include">GOV.UK on invoices</a> and <a href="{GOV}guidance/vat-guide-notice-700">VAT Notice 700</a>.</p>"""),
 dict(file="cis-deduction-example.html", title="How to work out a CIS deduction, with an example",
  desc="How Construction Industry Scheme deductions work on a subcontractor's invoice, with a worked example at 20%.",
  html=f"""<p>Under the Construction Industry Scheme (CIS), a contractor takes money off a subcontractor's payment and sends it to HMRC. It counts towards the subcontractor's tax and National Insurance.</p>
<h2>The rates</h2><ul><li><strong>20%</strong> if you're registered for CIS and the contractor can verify you</li><li><strong>30%</strong> if you aren't registered or can't be verified</li><li><strong>0%</strong> if you have gross payment status</li></ul>
<h2>The steps</h2><p>Start with the invoice total before VAT. Take off what the materials cost you. Then apply the rate to what's left.</p>
<h2>Example</h2><p>A registered subcontractor who isn't VAT registered invoices £1,000. That includes £300 of materials, which is what they paid for them.</p>
<table><tr><th>Step</th><th>Amount</th></tr><tr><td>Invoice total</td><td>£1,000</td></tr><tr><td>Less materials</td><td>£300</td></tr><tr><td>Amount CIS applies to</td><td>£700</td></tr><tr><td>Deduction at 20%</td><td>£140</td></tr><tr><td><strong>Paid to the subcontractor</strong></td><td><strong>£860</strong></td></tr></table>
<h2>Easy mistakes</h2><ul><li>Taking the deduction off the whole invoice, materials included.</li><li>Using the price you charged for materials. It should be what they cost you.</li><li>Working it out on a total that includes VAT.</li><li>Losing the deduction statements your contractor gives you. You'll need them to claim the tax back or set it against your bill.</li></ul>
<p>The contractor is responsible for the final figure. Sources: <a href="{GOV}what-you-must-do-as-a-cis-contractor/make-deductions-and-pay-subcontractors">GOV.UK on making deductions</a> and <a href="{GOV}what-you-must-do-as-a-cis-subcontractor/get-paid">GOV.UK on getting paid</a>.</p>"""),
 dict(file="vat-reverse-charge-trades.html", title="VAT reverse charge for trades: when it applies and what to write",
  desc="A plain guide to the construction VAT reverse charge for UK subcontractors, with an invoice example.",
  html=f"""<p>With the construction reverse charge, you don't collect VAT from your customer. They account for it to HMRC themselves.</p>
<h2>When it usually applies</h2><p>All of these need to be true:</p><ul><li>you and your customer are both VAT registered</li><li>the payment is reported under the Construction Industry Scheme (CIS)</li><li>the work is standard or reduced rated for VAT</li><li>your customer hasn't told you in writing that they're an end user or intermediary supplier</li></ul>
<p>So it won't apply when you're working for a homeowner. It's most common when you subcontract to a builder.</p>
<h2>What's an end user?</h2><p>It's a customer who uses the building work themselves and doesn't sell it on, such as a shop having its own premises refitted. They should tell you in writing, and then you charge VAT as normal.</p>
<h2>What to put on the invoice</h2><p>Say that the reverse charge applies and that the customer must account for the VAT. Show the VAT rate or amount, but leave it out of the total they pay you.</p>
<table><tr><th>£1,000 of standard-rated work</th><th>Amount</th></tr><tr><td>Work before VAT</td><td>£1,000</td></tr><tr><td>VAT added to this invoice</td><td>£0</td></tr><tr><td><strong>Total to pay</strong></td><td><strong>£1,000</strong></td></tr></table>
<p>You could write: “Reverse charge: customer to pay the VAT to HMRC. VAT at 20% is £200.”</p>
<p>Any CIS deduction still comes off separately. Sources: GOV.UK on <a href="{GOV}guidance/vat-domestic-reverse-charge-for-building-and-construction-services">when to use it</a>, <a href="{GOV}guidance/how-to-use-the-vat-reverse-charge-if-you-supply-building-and-construction-services">supplying services</a> and the <a href="{GOV}guidance/vat-reverse-charge-technical-guide">technical guide</a>.</p>"""),
]
