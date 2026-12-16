"""Writes the country guides for the Shopify Profit Calculator into blog/posts/.
Numbers in each worked example come straight from the calculator's own defaults (tools/shopify_examples.json)."""
import json, os, textwrap
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EX = json.load(open(os.path.join(ROOT, 'tools/shopify_examples.json'), encoding='utf-8'))
TOOL = '/free-tools/shopify-profit-calculator/'
HELP = 'https://help.shopify.com/en/manual/intro-to-shopify/pricing-plans/pricing-overview'

P = [
 dict(code='PK', slug='shopify-fees-in-pakistan', date='2026-12-18', publish='2026-12-18T04:00Z', where='Pakistan', kw='Shopify fees in Pakistan',
  title='Shopify Fees in Pakistan: Plans, COD, Tax and What You Really Keep (2027)', seo='Shopify Fees in Pakistan 2027: Plans, COD, Tax & Profit',
  desc='What Shopify really costs a Pakistani store: plan prices in dollars, the 2% fee on COD, courier tax and returns. With a free profit calculator.',
  intro="Every Pakistani seller knows the Shopify plan price. Almost nobody knows what Shopify, the courier, FBR and refused parcels take together. That gap is why a store can show 13x ROAS in Ads Manager and still have nothing in the bank at the end of the month.\n\nThis guide lists every cost a Shopify store in Pakistan pays, with the current numbers, and then runs a real example through our free calculator so you can see where the money goes.",
  tiles=[('Basic plan, billed yearly','US$19','a month, about Rs 5,263 at Rs 277 to the dollar'),('Shopify fee on your sales','2%','on Basic, because Shopify Payments is not available here'),('Tax withheld on COD','2% + 2%','income tax and sales tax for an active filer'),('Example store keeps','25.3%','after everything, at a 30% return rate')],
  plans=[('Basic','US$25','US$19','2%'),('Grow','US$65','US$49','1%'),('Advanced','US$399','US$299','0.6%')], planhead='Shopify fee on sales',
  plannote='Plans are billed in US dollars to a card, so your real cost moves with the exchange rate and your bank\'s charges. The monthly-billing prices are the ones most Pakistani sellers report; check your own admin before you choose.',
  pay="Shopify Payments does not work for stores based in Pakistan. That has one big consequence: Shopify charges its own transaction fee on top of whatever your gateway or courier takes. It is 2% on Basic, 1% on Grow and 0.6% on Advanced.\n\nShopify's pricing terms say this fee also applies to manual payment methods such as cash on delivery when a store is not on Shopify Payments. Since most Pakistani orders are COD, that 2% touches almost every sale. Check a recent Shopify bill to see exactly what your store is charged.\n\nOn top of that, your courier usually takes a COD handling fee, and a card gateway takes its own percentage on prepaid orders.",
  taxh='Tax: what the courier and gateway hold back',
  tax="Since the Finance Act 2025, couriers and payment gateways act as withholding agents for online sellers. On each delivered order they hold back:\n\n- **Income tax:** 2% on cash on delivery and 1% on digital payments if you are an active filer. Non-filers pay double: 4% and 2%.\n- **Sales tax:** 2% withheld on e-commerce orders.\n\nFor a small seller this is money that never reaches your account, so it belongs in your costing. The rules change with each budget, so confirm your own position with a tax adviser.",
  catch=[('Returns are the real killer.','In the example below, a 30% return rate costs about Rs 86,400 a month in wasted delivery, packaging and ad spend. The store survives up to roughly 53% returns, then turns into a loss.'),('Ads Manager flatters you.','It counts every order placed. The example shows 13.33x in Ads Manager but only 9.33x on delivered sales.'),('The dollar moves your costs.','Plan, apps and ads are all paid in dollars. A weaker rupee raises all three at once.')],
  links=[('Shopify pricing for Pakistan','https://www.shopify.com/pk-ur/pricing'),('Shopify Help: pricing plans and transaction fees',HELP),('FBR Circular 02 of 2025-26 on e-commerce withholding','https://download1.fbr.gov.pk/Docs/202584118361586CircularNO02of2025-26SalesTax%26FederalExcise.pdf')],
  qa=[('How much does Shopify cost in Pakistan?','The Basic plan is US$19 a month billed yearly, about Rs 5,263 at Rs 277 to the dollar. Grow is US$49 and Advanced US$299. On top of the plan, Shopify takes 2%, 1% or 0.6% of your sales because Shopify Payments is not available in Pakistan.'),('Does Shopify charge a fee on COD orders in Pakistan?','Shopify\'s pricing terms say its transaction fee applies to manual payment methods such as cash on delivery when the store is not using Shopify Payments, which is every store in Pakistan. Check your own bill to confirm.'),('Is Shopify profitable in Pakistan?','It can be, if your price covers returns. The number to watch is your return rate, not your ROAS. Run your own numbers in the calculator before you scale ads.')],
  tags='Shopify, Ecommerce, Pakistan, COD, Calculator'),
 dict(code='US', slug='shopify-fees-in-the-united-states', date='2026-12-20', publish='2026-12-20T14:00Z', where='the United States', kw='Shopify fees',
  title='Shopify Fees in the US: How Much Shopify Takes Per Sale (2027)', seo='Shopify Fees 2027: How Much Shopify Takes Per Sale (US)',
  desc='How much Shopify takes per sale in the US: plan prices, card rates by plan, premium card costs and a worked profit example. Free calculator included.',
  intro="\"2.9% plus 30 cents\" is the number every US seller quotes. It is also the reason so many stores misjudge their margin. The card rate is one line. The plan, premium cards, returns, shipping and ads are the other six, and they decide whether the store makes money.\n\nHere is what Shopify actually takes per sale in the United States, and what is left once the rest of the order is counted.",
  tiles=[('Basic plan','$39','a month, or $29 billed yearly'),('Standard online card rate','2.9% + 30c','on Basic with Shopify Payments'),('If you skip Shopify Payments','+2%','extra Shopify fee on Basic'),('Example store keeps','25.3%','after product, shipping, fees and ads')],
  plans=[('Basic','$39','$29','2.9% + 30c'),('Grow','$105','$79','2.7% + 30c'),('Advanced','$399','$299','2.5% + 30c')], planhead='Online card rate',
  plannote='Premium, business and Amex cards cost more: 3.5%, 3.3% and 3.1% plus 30 cents. Cards issued outside the US add about 1%. If a large share of your buyers use those cards, raise the rate in the calculator.',
  pay="With Shopify Payments you pay the card rate and nothing else to Shopify per order. If you use a different payment provider, Shopify adds its own fee of 2% on Basic, 1% on Grow and 0.6% on Advanced, on top of what that provider charges.\n\nOne detail that surprises new sellers: when you refund an order, the processing fee is generally not returned. A refunded order costs you the fee, the outbound shipping and often the return label.",
  taxh='Sales tax: added on top, not taken from your price',
  tax="There is no federal sales tax. Each state sets its own rules, and tax is added at checkout on top of your price. That means it passes through your store and does not reduce your margin, which is why the calculator leaves it out of profit for US stores.\n\nWhat you do need to track is where you are required to collect. Rules differ by state, so check with an accountant as you grow.",
  catch=[('The 30 cents hurts small orders.','On a $15 order the fixed fee alone is 2% of the sale, before the percentage.'),('The plan upgrade pays for itself later than you think.','In the example below, Basic is still the cheapest plan at 300 orders a month.'),('Refunds keep the fee.','An 8% return rate in the example costs about $697 a month once shipping, packaging and wasted ad spend are counted.')],
  links=[('Shopify pricing (US)','https://www.shopify.com/pricing'),('Shopify Help: US card rates by card type','https://help.shopify.com/en/manual/payments/shopify-payments/transactions/credit-card-rates'),('Shopify Help: pricing plans and transaction fees',HELP)],
  qa=[('How much does Shopify take per sale?','With Shopify Payments in the US, 2.9% + 30 cents on Basic, 2.7% + 30 cents on Grow and 2.5% + 30 cents on Advanced for standard online cards. Premium and Amex cards cost more.'),('What is the Shopify transaction fee if I use another gateway?','Shopify adds 2% on Basic, 1% on Grow and 0.6% on Advanced, on top of your payment provider\'s own fee.'),('Which Shopify plan is cheapest for me?','It depends on volume. Add the plan price to the fees at your monthly sales. The calculator does this for all three plans and marks the cheapest.')],
  tags='Shopify, Ecommerce, United States, Calculator'),
 dict(code='GB', slug='shopify-fees-in-the-uk', date='2026-12-22', publish='2026-12-22T09:00Z', where='the UK', kw='Shopify fees UK',
  title='Shopify Fees UK: Plans, Card Rates, VAT and Real Profit (2027)', seo='Shopify Fees UK 2027: Plans, Card Rates, VAT & Profit',
  desc='Shopify fees in the UK explained: plan prices in pounds, card rates by plan, when VAT starts eating your margin, and a free profit calculator.',
  intro="UK sellers get some of the lowest Shopify card rates in the world. They also face the cost that quietly rewrites a store's margin overnight: VAT registration. A shop that keeps 30% of every sale below the threshold keeps far less the month after it registers, with no change in sales.\n\nThis guide covers what Shopify charges a UK store and the VAT moment most calculators ignore.",
  tiles=[('Basic plan','£25','a month, or £19 billed yearly'),('Online card rate','2% + 25p','on Basic with Shopify Payments'),('VAT threshold','£90,000','taxable turnover in 12 months'),('Example store keeps','30.0%','before VAT registration')],
  plans=[('Basic','£25','£19','2% + 25p'),('Grow','£65','£49','1.7% + 25p'),('Advanced','£344','£259','1.5% + 25p')], planhead='Online card rate',
  plannote='These rates are for standard UK cards. Cards issued outside the UK and Amex cost more, and orders settled in another currency carry a conversion fee.',
  pay="With Shopify Payments you pay only the card rate. Use another provider and Shopify adds 2% on Basic, 1% on Grow and 0.6% on Advanced, on top of that provider's charge.\n\nBecause the UK rate is low, the fixed 25p matters more than the percentage on small baskets. On a £10 order it is 2.5% of the sale by itself.",
  taxh='VAT: the number that changes everything',
  tax="UK prices shown to shoppers include VAT. Below £90,000 of taxable turnover you do not have to register, and the whole price is yours. Once you register, 20% VAT sits inside every price, which means one sixth of each sale goes to HMRC.\n\nThe example store below sells about £151,000 a year, so it is already past the threshold. Switch the calculator's tax setting to \"included in my price\" and you will see the margin drop sharply. Plan your prices for that day before it arrives, and confirm the details with an accountant.",
  catch=[('Crossing £90,000 without repricing.','Many stores register and keep the same prices. The margin they had is gone.'),('Grow can be cheaper than Basic.','In the example, Grow costs £354 a month in total against £364 on Basic, because of the lower card rate.'),('Returns still cost.','At an 8% return rate the example loses about £455 a month to return shipping, packaging and wasted ads.')],
  links=[('Shopify pricing (UK)','https://www.shopify.co.uk/pricing'),('Shopify Help: Shopify Payments in the United Kingdom','https://help.shopify.com/en/manual/payments/shopify-payments/supported-countries/united-kingdom'),('Shopify Help: pricing plans and transaction fees',HELP)],
  qa=[('How much does Shopify cost in the UK?','Basic is £25 a month or £19 billed yearly, Grow £65 or £49, Advanced £344 or £259. Card rates with Shopify Payments are 2%, 1.7% and 1.5% plus 25p.'),('Do I pay VAT on Shopify sales?','Only once you are VAT registered, which is required above £90,000 of taxable turnover. After that, 20% VAT is inside your prices and comes out of every sale.'),('What does Shopify charge if I do not use Shopify Payments?','An extra 2% on Basic, 1% on Grow and 0.6% on Advanced.')],
  tags='Shopify, Ecommerce, United Kingdom, VAT, Calculator'),
 dict(code='AE', slug='shopify-fees-in-uae', date='2026-12-24', publish='2026-12-24T04:00Z', where='the UAE', kw='Shopify fees in UAE',
  title='Shopify Fees in the UAE: Plans, Card Rates, COD and VAT (2027)', seo='Shopify Fees in UAE 2027: Plans, Card Rates, COD & VAT',
  desc='What a Shopify store in the UAE pays: plan prices in dollars, card rates in dirhams, COD, 5% VAT and a worked profit example with a free calculator.',
  intro="Selling from Dubai or Abu Dhabi looks simple on paper: low VAT, high order values, buyers who pay by card. Then the first month closes and the numbers do not match, because the plan is billed in dollars, the card fee has a fixed dirham on every order, and part of the market still wants cash on delivery.\n\nHere is the full list of what a UAE Shopify store pays.",
  tiles=[('Basic plan','US$32','a month, or US$24 billed yearly'),('Online card rate','2.9% + AED 1','on Basic with Shopify Payments'),('VAT','5%','mandatory registration above AED 375,000'),('Example store keeps','27.8%','with 30% of orders on COD')],
  plans=[('Basic','US$32','US$24','2.9% + AED 1'),('Grow','US$92','US$69','2.8% + AED 1'),('Advanced','US$399','US$299','2.7% + AED 1')], planhead='Online card rate',
  plannote='Plans are billed in US dollars. With the dirham pegged at about 3.67 to the dollar, Basic on yearly billing is roughly AED 88 a month. International cards cost about 1% more than the rates above.',
  pay="Shopify Payments is now available in the UAE, but it is still rolling out and not every store has it. If yours does, you pay the card rate above. If it does not, you need a gateway such as the ones UAE merchants already use, and Shopify adds its own 2%, 1% or 0.6% on top of that gateway's fee. In the calculator, switch to \"another gateway\" and enter your gateway's rate.\n\nCash on delivery is still part of the market. Every COD parcel that is refused costs you delivery both ways, so set your COD share and return rate honestly.",
  taxh='VAT at 5%',
  tax="UAE VAT is 5%. Registration is mandatory once taxable supplies pass AED 375,000 in 12 months. After that, VAT is part of your price and comes out of each sale. The example below sells well above that level over a year, so the calculator will prompt you to switch the tax setting. Confirm your own position with a tax agent.",
  catch=[('The fixed dirham.','AED 1 on every order is small on a AED 220 basket and painful on a AED 40 one.'),('COD returns.','At a 12% return rate the example loses about AED 2,922 a month to delivery, packaging and wasted ads.'),('Assuming you have Shopify Payments.','If your store is not approved yet, your real fees are higher than the pricing page suggests.')],
  links=[('Shopify pricing for the UAE','https://www.shopify.com/ae-ar/pricing'),('Shopify Help: Shopify Payments in the United Arab Emirates','https://help.shopify.com/en/manual/payments/shopify-payments/supported-countries/united-arab-emirates'),('Shopify Help: pricing plans and transaction fees',HELP)],
  qa=[('How much does Shopify cost in the UAE?','Basic is US$32 a month or US$24 billed yearly, Grow US$92 or US$69, Advanced US$399 or US$299. Card rates with Shopify Payments start at 2.9% + AED 1.'),('Is Shopify Payments available in the UAE?','Yes, but it is still rolling out, so some stores do not have access yet. Without it, Shopify adds 2%, 1% or 0.6% on top of your gateway.'),('Do I charge VAT on Shopify in the UAE?','VAT is 5%, and registration is mandatory above AED 375,000 of taxable supplies in 12 months.')],
  tags='Shopify, Ecommerce, UAE, COD, VAT, Calculator'),
 dict(code='IN', slug='shopify-fees-in-india', date='2026-12-26', publish='2026-12-26T04:00Z', where='India', kw='Shopify fees in India',
  title='Shopify Fees in India: Plans, Gateway Charges, GST and COD (2027)', seo='Shopify Fees in India 2027: Plans, Gateway, GST & COD',
  desc='What Shopify costs an Indian store: plan prices in rupees, the extra 2% fee, gateway charges, GST inside your price and COD returns. Free calculator.',
  intro="Indian D2C founders love to share ROAS screenshots. Fewer share the profit and loss. Between GST inside the MRP, a gateway fee, Shopify's own fee on top and cash on delivery parcels that come back, a healthy looking store can run on a margin of a few rupees in every hundred.\n\nThis is the full cost stack for a Shopify store in India.",
  tiles=[('Basic plan','₹1,994','a month, or ₹1,499 billed yearly'),('Shopify fee on sales','2%','on Basic, as Shopify Payments is not available'),('Typical gateway fee','2% + GST','about 2.36% of the order'),('Example store keeps','11.1%','with GST at 18% and 25% returns')],
  plans=[('Basic','₹1,994','₹1,499','2%'),('Grow','₹7,447','₹5,599','1%'),('Advanced','₹30,164','₹22,680','0.6%')], planhead='Shopify fee on sales',
  plannote='Plan prices are before GST. Shopify bills Indian stores in rupees.',
  pay="Shopify Payments is not available in India, so every store uses a gateway such as Razorpay or Cashfree. That means two fees on each prepaid order: the gateway's charge, commonly 2% plus 18% GST on that fee, and Shopify's own transaction fee of 2% on Basic, 1% on Grow or 0.6% on Advanced.\n\nShopify's pricing terms say its fee also applies to manual methods such as cash on delivery when a store is not on Shopify Payments. Check your bill, and untick that option in the calculator if your store is not charged.",
  taxh='GST sits inside your price',
  tax="Indian prices are normally shown inclusive of GST, so part of every sale is tax you collect for the government. The rate depends on the product. At 18%, more than 15% of the price a customer pays is GST. The calculator takes that out before it works out your margin; change the rate to match your category, and speak to your CA about input credit.",
  catch=[('RTO, not CAC.','At a 25% return rate the example loses about ₹32,077 a month to forward and return shipping, packaging and wasted ads.'),('ROAS on placed orders.','Ads Manager shows 6.00x in the example. On delivered sales it is 4.50x, and the store needs 4.22x in Ads Manager just to break even.'),('Forgetting GST in the costing.','A margin worked out on MRP is not your margin.')],
  links=[('Shopify pricing for India','https://www.shopify.in/pricing'),('Shopify Help: pricing plans and transaction fees',HELP)],
  qa=[('How much does Shopify cost in India?','Basic is ₹1,994 a month or ₹1,499 billed yearly, Grow ₹7,447 or ₹5,599, Advanced ₹30,164 or ₹22,680, before GST.'),('What is the Shopify transaction fee in India?','2% on Basic, 1% on Grow and 0.6% on Advanced, charged on top of your payment gateway because Shopify Payments is not available in India.'),('How do I calculate profit on a Shopify store in India?','Take delivered sales, remove GST, then subtract product cost, shipping on every order sent, return shipping, gateway and Shopify fees, ads and fixed costs. The calculator does it in one screen.')],
  tags='Shopify, Ecommerce, India, COD, GST, Calculator'),
 dict(code='CA', slug='shopify-fees-in-canada', date='2026-12-27', publish='2026-12-27T14:00Z', where='Canada', kw='Shopify fees Canada',
  title='Shopify Fees in Canada: Plans, Card Rates, GST/HST and Profit (2027)', seo='Shopify Fees Canada 2027: Plans, Card Rates & GST/HST',
  desc='What Shopify costs a Canadian store: plan prices in CAD, card rates by plan, GST/HST and a worked profit example. Free Shopify profit calculator.',
  intro="Shopify is a Canadian company, but Canadian sellers do not get a home discount. Card rates are close to US levels, shipping across the country is expensive, and a parcel to another province can cost more than the product's margin.\n\nHere is what a Shopify store in Canada pays, and what it keeps.",
  tiles=[('Basic plan','C$49','a month, or C$37 billed yearly'),('Online card rate','2.8% + 30c','on Basic with Shopify Payments'),('GST registration','C$30,000','small supplier threshold'),('Example store keeps','17.4%','with C$12 shipping an order')],
  plans=[('Basic','C$49','C$37','2.8% + 30c'),('Grow','C$132','C$99','2.6% + 30c'),('Advanced','C$517','C$389','2.4% + 30c')], planhead='Online card rate',
  plannote='International and Amex cards cost more: 3.5%, 3.4% and 3.3% plus 30 cents.',
  pay="With Shopify Payments you pay the card rate only. With another provider Shopify adds 2% on Basic, 1% on Grow and 0.6% on Advanced.\n\nThe bigger line for most Canadian stores is shipping. In the example, delivery is C$3,600 a month against C$678 in card fees. Shipping is where the margin is won or lost.",
  taxh='GST/HST: added at checkout',
  tax="GST is 5% federally, and provinces add their own tax or use a combined HST, so the total a buyer pays depends on where they live. It is normally added on top at checkout, which means it does not come out of your price. You must register once you pass C$30,000 in revenue over four quarters. Check the details for your province with an accountant.",
  catch=[('Shipping distance.','A flat free-shipping promise can erase the margin on orders going across the country.'),('Thin break-even on returns.','The example store turns to a loss at about a 26% return rate.'),('Staying on the wrong plan.','At 300 orders a month Basic is still cheapest: C$715 in total against C$735 on Grow.')],
  links=[('Shopify pricing (Canada)','https://shopify.ca/pricing'),('Shopify Help: accepting payments with Shopify Payments in Canada','https://help.shopify.com/en/manual/payments/shopify-payments/supported-countries/canada/accepting-payments'),('Shopify Help: pricing plans and transaction fees',HELP)],
  qa=[('How much does Shopify cost in Canada?','Basic is C$49 a month or C$37 billed yearly, Grow C$132 or C$99, Advanced C$517 or C$389.'),('What are Shopify card rates in Canada?','2.8% + 30 cents on Basic, 2.6% on Grow and 2.4% on Advanced for standard online cards with Shopify Payments.'),('When do I have to charge GST on Shopify sales?','Once you pass the C$30,000 small supplier threshold. GST/HST is then added at checkout at the rate for the buyer\'s province.')],
  tags='Shopify, Ecommerce, Canada, Calculator'),
 dict(code='AU', slug='shopify-fees-in-australia', date='2026-12-28', publish='2026-12-27T22:00Z', where='Australia', kw='Shopify fees Australia',
  title='Shopify Fees in Australia: Plans, Card Rates, GST and Profit (2027)', seo='Shopify Fees Australia 2027: Plans, Card Rates & GST',
  desc='What Shopify costs an Australian store: plan prices in AUD, card rates by plan, when GST applies and a worked profit example. Free calculator.',
  intro="Australian stores pay some of the lowest Shopify card rates anywhere. So why do so many feel squeezed? Because the card rate was never the problem. Postage across a huge country, ad costs and the 10% GST that arrives at A$75,000 are what decide the margin.\n\nThis guide lays out each cost for a Shopify store in Australia.",
  tiles=[('Basic plan','A$56','a month, or A$42 billed yearly'),('Online card rate','1.7% + 30c','on Basic with Shopify Payments'),('GST threshold','A$75,000','turnover in 12 months'),('Example store keeps','24.1%','before GST registration')],
  plans=[('Basic','A$56','A$42','1.7% + 30c'),('Grow','A$149','A$114','1.55% + 30c'),('Advanced','A$575','A$431','1.35% + 30c')], planhead='Online card rate',
  plannote="These are the rates on Shopify's Australian pricing page in December 2026. Some guides still quote 1.75%, 1.6% and 1.4%, so check the rate in your own admin. Amex and international cards cost more.",
  pay="With Shopify Payments you pay the card rate only. With another provider Shopify adds 2% on Basic, 1% on Grow and 0.6% on Advanced.\n\nBecause the percentage is low, upgrading plans rarely pays back on fees alone. In the example, Basic stays cheapest at 300 orders a month: A$540 in total against A$576 on Grow.",
  taxh='GST: 10% inside your price',
  tax="Australian prices are shown including GST. You must register once turnover reaches A$75,000 in 12 months. From then on, one eleventh of every sale is GST. The example store sells well over that in a year, so the calculator will suggest switching the tax setting. Work your pricing out for that point early, and confirm with your accountant.",
  catch=[('Pricing as if GST will never apply.','It applies sooner than most new stores expect.'),('Postage.','Delivery is A$3,000 a month in the example, six times the card fees.'),('Returns.','An 8% return rate costs the example about A$964 a month.')],
  links=[('Shopify pricing (Australia)','https://www.shopify.com.au/pricing'),('Shopify Help: pricing plans and transaction fees',HELP)],
  qa=[('How much does Shopify cost in Australia?','Basic is A$56 a month or A$42 billed yearly, Grow A$149 or A$114, Advanced A$575 or A$431.'),('What are Shopify card rates in Australia?','From 1.7% + 30 cents on Basic, 1.55% on Grow and 1.35% on Advanced for standard online cards with Shopify Payments.'),('Do I pay GST on Shopify sales in Australia?','Once you are registered, which is required at A$75,000 turnover, 10% GST is inside your prices.')],
  tags='Shopify, Ecommerce, Australia, GST, Calculator'),
 dict(code='DE', slug='shopify-fees-in-europe', date='2026-12-29', publish='2026-12-29T09:00Z', where='Europe', kw='Shopify fees in Europe',
  title='Shopify Fees in Europe: Plans, Card Rates and VAT by Country (2027)', seo='Shopify Fees Europe 2027: Plans, Card Rates & VAT',
  desc='Shopify fees for EU stores: plan prices in euros, card rates, VAT in Germany, France, the Netherlands, Ireland, Italy and Spain. Free calculator.',
  intro="A European Shopify store can sell a product for the same price as a US store and keep far less. The reason is one line that US sellers never see inside their price: VAT of 19% to 23%.\n\nHere is what Shopify charges in the eurozone, how VAT changes the result, and a worked example for a store in Germany.",
  tiles=[('Basic plan','€32','a month, or €24 billed yearly'),('Online card rate','from 2% + €0.25','on Basic with Shopify Payments'),('VAT inside the price','19% to 23%','depending on the country'),('Example store keeps','12.4%','in Germany at 19% VAT')],
  plans=[('Basic','€32','€24','2% + €0.25'),('Grow','€92','€69','1.7% + €0.25'),('Advanced','€384','€289','1.5% + €0.25')], planhead='Online card rate',
  plannote="Prices and rates are from Shopify's pricing page for Ireland and exclude VAT. Card rates differ a little between EU countries, so check your own admin. Amex and international cards cost more: 3.1%, 2.7% and 2.5% plus €0.25.",
  pay="With Shopify Payments you pay the card rate only. With another provider Shopify adds 2% on Basic, 1% on Grow and 0.6% on Advanced.\n\nLocal payment methods matter in Europe. Buyers in the Netherlands, Belgium and Germany often prefer bank-based methods over cards, and each method has its own rate.",
  taxh='VAT by country',
  tax="Prices shown to EU shoppers include VAT, so it comes out of every sale:\n\n| Country | Standard VAT |\n|---|---|\n| Germany | 19% |\n| France | 20% |\n| Netherlands | 21% |\n| Ireland | 23% |\n| Italy | 22% |\n| Spain | 21% |\n\nIf you sell to shoppers in other EU countries and those sales pass EUR 10,000 a year, you charge the buyer's VAT rate, usually through the One Stop Shop scheme. If you reclaim VAT on your costs, enter costs without VAT in the calculator. Rules for small businesses differ by country, so confirm with your tax adviser.",
  catch=[('Copying US prices.','The same price leaves less after 19% to 23% VAT.'),('High break-even ROAS.','The German example needs 3.06x on delivered sales to break even, against about 2x for the US example.'),('Returns.','The example turns to a loss at about a 24% return rate, and fashion stores in Europe often see more.')],
  links=[('Shopify pricing (Ireland, EUR)','https://shopify.com/ie/pricing'),('Shopify Help: pricing plans and transaction fees',HELP),('Shopify Help: Markets fees and costs','https://help.shopify.com/en/manual/markets/pricing/fees')],
  qa=[('How much does Shopify cost in Europe?','In the eurozone, Basic is €32 a month or €24 billed yearly, Grow €92 or €69, Advanced €384 or €289, before VAT.'),('What are Shopify card rates in the EU?','From 2% + €0.25 on Basic, 1.7% on Grow and 1.5% on Advanced with Shopify Payments. Rates differ slightly by country.'),('How does VAT affect Shopify profit?','VAT is inside your price, so at 19% about 16% of what the customer pays is tax. Work out your margin on the price without VAT.')],
  tags='Shopify, Ecommerce, Europe, Germany, VAT, Calculator'),
]

def money_rows(lst):
    rows = []
    for l in lst:
        a, b = l.split(' = ', 1)
        rows.append(f'| {a} | {b} |')
    return '\n'.join(rows)

done = []
for p in P:
    e = EX[p['code']]
    tiles = ''.join(f'<div class="tile{" g" if i == 0 else ""}"><small>{a}</small><b>{b}</b><span>{c}</span></div>' for i, (a, b, c) in enumerate(p['tiles']))
    plans = '\n'.join(f'| {a} | {b} | {c} | {d} |' for a, b, c, d in p['plans'])
    qa = '\n\n'.join(f'### {q}\n\n{a}' for q, a in p['qa'])
    catch = '\n'.join(f'- **{a}** {b}' for a, b in p['catch'])
    links = '\n'.join(f'- [{a}]({b})' for a, b in p['links'])
    low = p['code'].lower()
    series = ''
    if done:
        series = '\n\n## Other country guides\n\n' + '\n'.join(f'- [{t}](/blog/{s}/)' for s, t in done)
    md = f"""---
title: {p['title']}
seo_title: {p['seo']}
description: {p['desc']}
date: {p['date']}
publish: {p['publish']}
cover: /blog/covers/{p['slug']}.jpg
cover_alt: Shopify profit calculator result for a store in {p['where']}
tags: {p['tags']}
---

{p['intro']}

<div class="panel"><h2>{p['kw']}, at a glance</h2><p>Checked against Shopify's pricing pages in December 2026.</p>
<div class="tiles">{tiles}</div></div>

Want your own numbers first? Open the [free Shopify profit calculator]({TOOL}#{low}) with {p['where']} already selected.

## Quick answers

{qa}

## Shopify plan prices in {p['where']}

| Plan | Billed monthly | Billed yearly (per month) | {p['planhead']} |
|---|---|---|---|
{plans}

{p['plannote']}

## Payment fees: what Shopify takes on each order

{p['pay']}

## {p['taxh']}

{p['tax']}

## A worked example: 300 orders a month

We ran the calculator's starting example for {p['where']}: 10 orders a day for 30 days. These are example inputs, not averages for the market, so replace them with your own.

![Shopify profit calculator result for {p['where']}](/blog/covers/{p['slug']}-tool.jpg)

| Line | Per month |
|---|---|
{money_rows(e['list'])}

The store keeps **{e['margin']}** of sales, or {e['per']} per delivered order. Its real ROAS is {e['roas']} and it breaks even at {e['beroas']}. It can pay up to {e['becpa']} in ads for one order and is paying {e['cpa']}.

{e['truth']}

## Where sellers in {p['where']} lose money

{catch}

## Work out your own numbers

The [Shopify profit calculator]({TOOL}#{low}) is free and needs no sign up. Pick your country, enter your orders, price, costs, return rate and ad spend, and it shows your net profit, margin, real ROAS, break-even ROAS, the highest return rate you can survive and the cheapest Shopify plan for your volume.

If the result shows a problem, that is the work we do. Digital Lineup builds [online stores that convert](/website-design-agency/), shoots [product photography](/product-photography/) that matches what arrives at the door, and runs [Meta ads](/meta-ads-agency/) against your break-even cost per order, not against a vanity ROAS.

## Sources

{links}

Rates and tax rules change. This guide is general information, not tax advice.{series}
"""
    open(os.path.join(ROOT, 'blog/posts', p['slug'] + '.md'), 'w', encoding='utf-8').write(md)
    done.append((p['slug'], p['title'].split(':')[0]))
    assert '—' not in md, p['slug']
    print(p['slug'], len(md.split()))
