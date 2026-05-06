"use client"
import RouteSearch from "@/components/routeSearch";
import WeatherInfo from "@/components/weatherInfo";
import RouteOptimizeResult from "@/components/routeOptimizeResult";
import { useState, useEffect } from "react";
import { useParams, useSearchParams } from "next/navigation";

type RouteNode = {
    name: string;
};

export default function RouteResultPage(){
    const params = useParams();
    
    const start = params.start as string;
    const end = params.end as string;
    const leavingTime = params.leavingTime as string;

    const [route,setRoute] = useState<RouteNode[]|null>(null);

    useEffect(() => {
        async function fetchRoute() {
            if(!start || !end || !leavingTime) return;

            const res = await fetch('http://127.0.0.1:8000/api/search/', {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                },
                body: JSON.stringify({
                    start,
                    end,
                    leavingTime,
                }),
            });

            const data = await res.json();
            setRoute(data.route || []);
        }
        fetchRoute();
    }, [start, end, leavingTime]);

    function handleFindAlternative(){
        console.log("Find alternative route has clicked.");

        // Call backend refresh new route
    };

    return(
        <main className="min-h-screen flex">
            {/* Route search up, Weather info bottom, ALL LEFT */}
            <div className="w-full max-w-md p-6 flex flex-col gap-1">
                <RouteSearch />
                <WeatherInfo />    
            </div>

            {/* Route optimize result, ALL RIGHT */}
            <div className="w-full max-w-md p-6 flex flex-col gap-1">
                <RouteOptimizeResult 
                    route={route || []} 
                    onFindAlternative={handleFindAlternative}
                />
            </div>
        </main>
    );
}