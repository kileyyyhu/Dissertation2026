'use client';

import { useRouter } from "next/navigation";
import { useState } from "react";



export default function RouteSearch() {

    const [scenario, setScenario] = useState("scenario1")
    const router = useRouter();
    
    function handleSearch(formData: FormData) {
        const start = formData.get("start")?.toString() || "";
        const end = formData.get("end")?.toString() || "";

        router.push(`/routeResult/${encodeURIComponent(start)}/${encodeURIComponent(end)}?scenario=${scenario}`
        );
        
    }

    return(
        <div className="flex justify-center items-center w-full">

            {/* Search Card */}
            <div className="bg-cardbackground p-8 rounded-2xl w-full max-w-2xl">

                {/* Title */}
                <h2 className="text-white text-2xl mb-6 font-bold">Route search</h2>
                
                {/* Form */}
                <form action={handleSearch} className="flex flex-col gap-4 w-full bg-cardbackground rounded-2xl">
                    
                    {/* Start location */}
                    <h2 className="text-white font-semibold">Start</h2>
                    <input 
                        name = "start"
                        placeholder="Enter start station"
                        className="px-3 py-2 bg-white text-grey outline-none focus:ring-4 focus:ring-searchbutton rounded"
                    />
                    
                    {/* End location */}
                    <h2 className="text-white font-semibold">End</h2>
                    <input 
                        name = "end"
                        placeholder="Enter end station"
                        className="px-3 py-2 bg-white text-grey outline-none focus:ring-4 focus:ring-searchbutton rounded"
                    />

                    {/* Scenario select */}
                    <h2 className="text-white font-semibold">Scenario select</h2>
                    <div className="flex gap-2 items-center">
                        <select
                            name="scenario"
                            value={scenario}
                            onChange={(e) => setScenario(e.target.value)}
                            className="px-4 py-2 rounded w-full text-black bg-white outline-none focus:ring-4 focus:ring-searchbutton"
                        >
                            <option value="scenario1">Scenario 1 (Guildford - Ascot)</option>
                            <option value="scenario2">Scenario 2 (Southampton - Ascot)</option>
                        </select>
                            
                    </div>

                    
                    <button
                        type = "submit"
                        className="bg-searchbutton text-white font-semibold py-2 rounded mt-2"
                    >
                        Search
                    </button>
                </form>
            </div>
        </div>
        
    )
}