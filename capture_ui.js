const puppeteer = require("/Users/huubang/.gemini/antigravity/scratch/node_modules/puppeteer-core");
const path = require("path");

const OUT_DIR = "/Users/huubang/.gemini/antigravity/scratch/petcare_oracle23ai/report/screenshots";

(async () => {
  const browser = await puppeteer.launch({
    executablePath: "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    headless: "new",
    args: ["--no-sandbox", "--disable-setuid-sandbox"],
    defaultViewport: { width: 1360, height: 850 },
  });

  const page = await browser.newPage();
  await page.goto("http://127.0.0.1:8010/", { waitUntil: "networkidle2" });
  await new Promise((r) => setTimeout(r, 800));

  // 1. Overview
  await page.screenshot({ path: path.join(OUT_DIR, "01_overview.png") });

  // 2. Customers & Pets JSON
  await page.click('button[data-tab="customers"]');
  await new Promise((r) => setTimeout(r, 400));
  await page.screenshot({ path: path.join(OUT_DIR, "02_customers_pets.png") });

  // 3. Bookings & Dispatch
  await page.click('button[data-tab="bookings"]');
  await new Promise((r) => setTimeout(r, 400));
  await page.screenshot({ path: path.join(OUT_DIR, "03_bookings_dispatch.png") });

  // 4. AI Vector Search
  await page.click('button[data-tab="vector"]');
  await new Promise((r) => setTimeout(r, 300));
  await page.type("#vectorQuery", "gói spa cho chó sợ tiếng ồn lớn");
  await page.click('#tab-vector form button[type="submit"], #tab-vector form button');
  await new Promise((r) => setTimeout(r, 1500));
  await page.screenshot({ path: path.join(OUT_DIR, "04_vector_search.png") });

  // 5. Invoices & Payment
  await page.click('button[data-tab="invoices"]');
  await new Promise((r) => setTimeout(r, 400));
  await page.screenshot({ path: path.join(OUT_DIR, "05_invoices_payment.png") });

  // 6. Reports & Graph
  await page.click('button[data-tab="reports"]');
  await new Promise((r) => setTimeout(r, 1000));
  await page.screenshot({ path: path.join(OUT_DIR, "06_reports_graph.png") });

  await browser.close();
  console.log("SCREENSHOTS_DONE");
})();
