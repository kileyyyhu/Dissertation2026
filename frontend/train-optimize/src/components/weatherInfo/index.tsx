'use client';

import { useEffect, useState } from "react";


type Props = {
    start: string;
    end: string;
    scenario: string;
};

type weather = {
    condition? : string;
    temperature?: number;

};

type StationWeather = {
    crs: string;
    name: string;
    lat: number;
    lon: number;
    weather: weather;
};

export default function WeatherInfo({ start, end, scenario }:Props){

    const [routeWeather, setRouteWeather] = useState<StationWeather[]>([]);

    const [loading, setLoading] = useState(false);

    useEffect (() => {
        
        const controller = new AbortController();


        async function fetchData() {

            setLoading(true);

            try{

                const res = await fetch (
                    "http://127.0.0.1:8000/api/search/", {
                        method: "POST",
                        headers: {
                            "Content-Type": "application/json",
                        },
                        signal: controller.signal,
                        body: JSON.stringify({start, end, scenario}),
                    }
                );

                // test
                console.log("WEATHER SCENARIO IS:", scenario)
                
                if(!res.ok){
                    console.error("API error:", await res.text());
                    setRouteWeather([]);
                    return;
                }
                
                const data = await res.json();
                
                if(!controller.signal.aborted){
                    setRouteWeather(data.stations ?? []);
                }
                

            } catch (err:any){
                if(err.name === "AbortError"){
                    return;
                }
                console.error("Fetch failed:", err);
            }
            
            finally {
                setLoading(false);
            }
        }

        if (start && end) {
            setRouteWeather([]);
            fetchData();
        }

        return () => controller.abort();

    },[start,end,scenario]);

    return(
        <div className="flex justify-center items-center w-full">
            
            {/* Weather Card */}
            <div className="bg-cardbackground p-8 rounded-2xl w-full max-w-md text-white max-h-120 overflow-auto">
                {/* Title */}
                <h2 className="text-white text-2xl mb-6 font-bold">
                    {loading 
                        ? "Loading weather.." 
                        : "Route Weather"
                    }
                </h2>

                {/* Location Temperature */}
                <div className="flex flex-col gap-3">
                    {loading ? (
                        <p className="text-white">Loading weather data..</p>
                    ):(
                        routeWeather.map((station, i) => (
                            <div
                                key={i}
                                className="p-4 rounded-2xl"
                            >
                                {/* station name */}
                                <p className="text-xl font-semibold">
                                    {station.name} ({station.crs})
                                </p>

                                {/* weather info */}
                                <div className="mt-2 text-s">
                                    <p>
                                        Condition: {station.weather?.condition ?? "Unknown"}
                                    </p>
                                    <p>
                                        Temperature: {" "}
                                        {station.weather?.temperature ?? "N/A"}°C
                                    </p>
                                </div>
                            </div>
                        ))
                    )}
                    
                </div>


            </div>
        </div>
    )
}