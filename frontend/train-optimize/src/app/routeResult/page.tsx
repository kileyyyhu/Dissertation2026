"use client"
import RouteSearch from "@/components/routeSearch";
import WeatherInfo from "@/components/weatherInfo";
import RouteOptimizeResult from "@/components/routeOptimizeResult";
import { useState } from "react";

type RouteNode = {
    name: string;
};

export default function RouteResultPage(){

    // temporary sample route data
    const [route,setRoute] = useState<RouteNode[]>([]);

    function handleSearchRoute(start: string, end:string, leavingTime: string){
    console.log(start, end, leavingTime);

        //Backend API Here
        setRoute([
            {name:start},
            {name:"Transfer"},
            {name:end},
        ]);
    }

    function handleFindAlternative(){
        console.log("Find alternative route has clicked.");

        // Call backend refresh new route
    };

    return(
        <main className="min-h-screen flex">
            {/* Route search up, Weather info bottom, ALL LEFT */}
            <div className="w-full max-w-md p-6 flex flex-col gap-1">
                <RouteSearch onSearch={handleSearchRoute}/>
                <WeatherInfo />    
            </div>

            {/* Route optimize result, ALL RIGHT */}
            <div className="w-full max-w-md p-6 flex flex-col gap-1">
                <RouteOptimizeResult route={route} onFindAlternative={handleFindAlternative}/>
            </div>
        </main>
    );
}