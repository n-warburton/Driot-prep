import axios from "axios";

async function getJoke() {
  try {
    const response = await axios.get("https://icanhazdadjoke.com/", {
      headers: { Accept: "application/json" }
    });
    console.log("API Response:", response.data.joke);
  } catch (err) {
    console.error("API request failed:", err.message);
  }
}

getJoke();
