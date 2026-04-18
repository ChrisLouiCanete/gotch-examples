// Create a task on Gotch API
const API_KEY = process.env.GOTCH_API_KEY;
const BASE_URL = "https://api.gotch.dev/v1";

async function main() {
  const resp = await fetch(`${BASE_URL}/tasks`, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${API_KEY}`,
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      prompt: "Pick up my dry cleaning from Van Ness Ave, SF",
      budget_usd: 30,
    }),
  });

  const task = await resp.json();
  console.log(`Task created: ${task.task_id}`);
  console.log(`Title: ${task.generated.title}`);
  console.log(`Marketplace: ${task.marketplace || "serbiz"}`);
  console.log(`Status: ${task.status}`);
}

main().catch(console.error);
