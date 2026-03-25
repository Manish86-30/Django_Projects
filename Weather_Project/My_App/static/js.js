// Weather codes mapping
const weatherCodes = { /* keep your weather_codes object as-is */ };

// DOM Elements
const searchForm = document.getElementById("search-box");
const weatherDetailsElem = document.getElementById("weather-details");
const locationTxt = document.getElementById("location");
const weatherCondIcon = document.getElementById("weather-condition-icon");
const weatherCondName = document.getElementById("weather-condition-name");
const temperatureTxt = document.getElementById("temperature");
const humidityTxt = document.getElementById("humidity");
const windSpeedTxt = document.getElementById("wind-speed");
const locationInput = document.getElementById("location-input");
const dailyForecastElems = document.getElementById("daily-forecast");
const errTxt = document.getElementById("errTxt");

// Helper: Get coordinates from location name
async function getCoordinates(location) {
    const res = await fetch(`https://geocoding-api.open-meteo.com/v1/search?name=${encodeURIComponent(location)}&count=1`);
    const data = await res.json();
    if (!data.results || data.results.length === 0) throw new Error("Location not found");
    const result = data.results[0];
    return { name: result.name, lat: result.latitude, lon: result.longitude };
}

// Helper: Get weather data
async function getWeather(location) {
    const { name, lat, lon } = await getCoordinates(location);
    const res = await fetch(
        `https://api.open-meteo.com/v1/forecast?latitude=${lat}&longitude=${lon}&current_weather=true&daily=weathercode,temperature_2m_max,temperature_2m_min,time`
    );
    const data = await res.json();
    return { name, current: data.current_weather, daily: data.daily };
}

// Helper: Render current weather
function renderCurrentWeather(weather) {
    const { temperature, windspeed, weathercode, is_day } = weather.current;
    const weatherCondition = weatherCodes[weathercode] || { name: "Unknown", icons: { day: "clear.svg", night: "clear-night.svg" } };
    const icon = is_day ? weatherCondition.icons.day : weatherCondition.icons.night;

    locationTxt.textContent = weather.name;
    temperatureTxt.textContent = temperature;
    windSpeedTxt.textContent = windspeed;
    weatherCondName.textContent = weatherCondition.name;
    weatherCondIcon.src = `https://arsentech.github.io/source-codes/weather-assets/${icon}`;
}

// Helper: Render daily forecast
function renderDailyForecast(daily) {
    dailyForecastElems.innerHTML = "";
    const { weathercode, temperature_2m_max, temperature_2m_min, time } = daily;

    for (let i = 0; i < weathercode.length; i++) {
        const code = weathercode[i];
        const weatherCondition = weatherCodes[code] || { name: "Unknown", icons: { day: "clear.svg", night: "clear-night.svg" } };
        const elem = document.createElement("div");
        elem.className = "card";
        elem.innerHTML = `
            <img src="https://arsentech.github.io/source-codes/weather-assets/${weatherCondition.icons.day}" alt="${weatherCondition.name}" width="100" height="100" />
            <div class="temps">
                <p class="temp" title="Max Temp">${temperature_2m_max[i]}°C</p>
                <p class="temp" title="Min Temp">${temperature_2m_min[i]}°C</p>
            </div>
            <p class="date">${time[i]}</p>
        `;
        dailyForecastElems.appendChild(elem);
    }
}

// Event: Form submit
searchForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    weatherDetailsElem.classList.remove("active");
    dailyForecastElems.innerHTML = "";
    const location = locationInput.value.trim();

    if (!location) {
        errTxt.textContent = "Please enter a location to get weather details";
        return;
    }
    errTxt.textContent = "";

    try {
        const weather = await getWeather(location);
        renderCurrentWeather(weather);
        renderDailyForecast(weather.daily);
        weatherDetailsElem.classList.add("active");
    } catch (err) {
        console.error(err);
        errTxt.textContent = "Location not found or API error";
    }
});