'use client';

import { useState } from "react";
import { useMemo } from "react";

type WeatherInfo = {
    condition?: string;
    temperature?: number;
    risk_level?: number;
};

type RouteNode = {
    crs: string;
    name: string;
    lat: number;
    lon: number;
};

type RouteNodeWithWeatherInfo = RouteNode & {
    weather?: WeatherInfo;
};

type RouteOptimizeResultProps = {
    route: RouteNodeWithWeatherInfo[];
    start: string;
    end: string;
    scenario: string;
};


export default function RouteOptimizeResult({route, start, end, scenario}:RouteOptimizeResultProps){
    
    // Highlight weather risk station with colour
    // Risk_level = 3, Red
    // Risk_level = 2, Yellow
    // Risk_level = 1, White, unchanged
    function getRiskColour(risk_level?: number){
        switch(risk_level) {
            // Low
            default:
                return "text-white";

            // Medium
            case 2:
                return "text-yellow-400";
            
            // High
            case 3:
                return "text-red-400";
            
        }
    }
    const cache_key = useMemo(
        () => `${start}-${end}-${scenario}`,
        [start,end,scenario]
    );

    const [altRoute, setAltRoute] = useState<RouteNodeWithWeatherInfo[] | null>(null);

    const [loading, setLoading] = useState(false);

    const showRoute = altRoute ?? route;

    const weatherRisk = showRoute.length ? Math.max(...showRoute.map(n => n.weather?.risk_level ?? 1)) : 1;

    const isAltLoading = loading;
    
    const handleRouteButton = async () => {

        if(altRoute) return;

        setLoading(true);

        try{

            // show the Find alternative route option
            const res = await fetch("http://127.0.0.1:8000/api/search/", {
                method: "POST",
                headers: {"Content-Type": "application/json"},
                body: JSON.stringify({
                    start,
                    end,
                    scenario,
                    mode: "weather_impact"
                    })
            });

            if(!res.ok) {
                console.error("Route API failed")
                console.error(await res.text());
                return;
            }

            const data = await res.json();

            const stations = data.stations;

            setAltRoute(stations);

        }finally{
            setLoading(false);
        }
    
    };

    return(
        <div className="flex justify-center items-center w-full">

            {/* Optimize Card */}
            <div className="bg-cardbackground p-8 rounded-2xl w-full max-w-md text-white">
                {/* Title */}
                <h1 className="text-white text-2xl mb-6 font-bold">Route optimization result</h1>
                <p className="text-white text-2xl mb-6 font-bold">
                    {
                        weatherRisk === 1
                        ? "Congrat! Your journey was not affected"
                        : weatherRisk === 2
                            ? "Minor delays possible"
                            : "Delays/Disruptions are likely to happen"
                    }
                </p>
                <p className="text-white text-2xl mb-6 font-bold">
                    Classified as 
                    {
                        weatherRisk === 1
                        ? " Low "
                        : weatherRisk === 2
                            ? " Medium "
                            : " High "
                    }
                    weather impact
                </p>

                {/* Route display */}
                <div className="mb-6 grid grid-cols-2 gap-6">

                    {/* Normal Route */}
                    <div>
                        <p className="text-sm font-semibold mb-2">Normal Route</p>
                        <div className="flex flex-col items-start gap-1 text-lg font-bold">
                            {route.map((node, index) => (
                                <div key={node.crs} className="flex flex-col items-start">
                                    <span className={`
                                        ${getRiskColour(node.weather?.risk_level)}
                                        font-bold
                                    `}>
                                        {node.crs}
                                    </span>

                                    {index !== route.length - 1 && (
                                        <span className="text-white font-bold ml-1">
                                            →
                                        </span>
                                    )}
                                </div>
                            ))}
                        </div>
                    </div>

                    {/* Weather Route */}
                    <div>
                        <p className="text-sm font-semibold mb-2">Weather Impact Route</p>

                        <div className="flex flex-col items-start gap-1 text-lg font-bold">
                            {loading && !altRoute ? (
                                <p className="text-white">
                                    Loading alternative routes...
                                </p>
                            ): altRoute ? (
                                altRoute.map((node, index) => (
                                    <div key={node.crs} className="flex flex-col items-start">
                                        <span className={`
                                            ${getRiskColour(node.weather?.risk_level)}
                                            font-bold
                                        `}>
                                            {node.crs}
                                        </span>

                                        {index !== altRoute.length - 1 && (
                                            <span className="text-white ml-1">
                                                →
                                            </span>
                                        )}
                                    </div>
                                ))
                            ):(
                                <p className="text-white"> Click button to generate </p>
                            )}
                        </div>
                    </div>
                </div>
                <button 
                    className="bg-searchbutton text-white font-semibold py-2 rounded w-full"
                    onClick={handleRouteButton}
                    disabled={loading}
                >   
                    {loading
                        ? "Loading routes..."
                        : altRoute
                            ? "Show normal routes"
                            : "Find alternative routes"
                    }                    
                </button>
            </div>
        </div>
    )
}