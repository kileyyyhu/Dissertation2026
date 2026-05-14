"use client"
import RouteSearch from "@/components/routeSearch";
import WeatherInfo from "@/components/weatherInfo";
import RouteOptimizeResult from "@/components/routeOptimizeResult";
import { useState, useEffect } from "react";
import { useParams } from "next/navigation";
import { useSearchParams } from "next/navigation";

type RouteNode = {
    crs:string;
    name: string;
    lat: number;
    lon: number;
};

type WeatherInfo = {
    condition?: string;
    temperature?: number;
};

type RouteNodeWithWeatherInfo = RouteNode & {
    weather?: WeatherInfo;
};

export default function RouteResultPage(){
    const params = useParams();
    
    const start = params.start as string;
    const end = params.end as string;
    
    const searchParams = useSearchParams();
    const scenario = searchParams.get("scenario")
    const [route,setRoute] = useState<RouteNodeWithWeatherInfo[]>([]);

    // Route Image
    const scenarioImagesMap: Record<string, string> ={
        scenario1: "/rail_network_graph1.png",
        scenario2: "/rail_network_graph2.png"
    };

    // Select Image
    const scenarioImages = scenarioImagesMap[scenario ?? "scenario1"];

    useEffect(() => {
        async function fetchRoute() {
            if(!start || !end ) {
                console.warn("Missing route params");
                return;
            }

            try{
                const res = await fetch('http://127.0.0.1:8000/api/search/', {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json",
                    },
                    body: JSON.stringify({
                        start,
                        end,
                        scenario,
                    }),
                });

                const data = await res.json();

                console.log("API Response: ", data);

                const routeData = data.route ?? data.stations ?? [];

                if(Array.isArray(routeData)){
                    setRoute(routeData);
                }else{
                    setRoute([]);
                }
            } catch (error) {
                console.error("Route fail to fetch: ", error);
                setRoute([]);
            }
        }
        fetchRoute();
    }, [start, end, scenario]);

    return(
        <main className="min-h-screen flex">
            {/* Route search up, Weather info bottom, ALL LEFT */}
            <div className="w-full max-w-md p-6 flex flex-col gap-1">
                <RouteSearch />
                <WeatherInfo 
                    start = {start}
                    end = {end}
                    scenario = {scenario || "scenario1"}
                />    
            </div>

            {/* Route optimize result, ALL RIGHT */}
            <div className="w-full max-w-md p-6 flex flex-col gap-3">
                <RouteOptimizeResult 
                    route={route} 
                    start={start}
                    end={end}
                    scenario={scenario || "scenario1"}
                />

                {scenarioImages && (
                    <div className="w-full">
                        <img
                            src = {scenarioImages}
                            alt = {`Scenario ${scenario}`}
                            className="w-full h-auto object-contain"
                        />
                    </div>
                )}
            </div>
        </main>
    );
}