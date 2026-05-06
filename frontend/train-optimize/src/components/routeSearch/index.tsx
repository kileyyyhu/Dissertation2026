'use client';

import { useRouter, usePathname, useSearchParams } from "next/navigation";

type Props = {
    onSearch: (start: string, end: string, leavingTime: string) => void;
};

export default function RouteSearch({ onSearch }: Props) {
    const searchParams = useSearchParams();
    const pathname = usePathname();
    const { replace } = useRouter();

    function handleSearch(formData: FormData) {
        const params = new URLSearchParams(searchParams.toString());

        const start = formData.get("start")?.toString() || "";
        const end = formData.get("end")?.toString() || "";
        const leavingTime = formData.get("time")?.toString() || "";

        // update URL
        //replace(`${pathname}?${params.toString()}`);
        onSearch(start,end,leavingTime);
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
                        className="px-3 py-2 round bg-white text-grey outline-none focus:ring-4 focus:ring-searchbutton rounded"
                    />
                    
                    {/* End location */}
                    <h2 className="text-white font-semibold">End</h2>
                    <input 
                        name = "end"
                        placeholder="Enter end station"
                        className="px-3 py-2 round bg-white text-grey outline-none focus:ring-4 focus:ring-searchbutton rounded"
                    />
                    
                    {/* Leaving Time */}
                    <h2 className="text-white font-semibold">Out</h2>
                    <div className="flex gap-2 items-center">
                        {/* Leaving hour */}
                        <select
                            name="hr"
                            className="px-4 py-2 rounded text-black w-1/2 bg-white outline-none focus:ring-4 focus:ring-searchbutton"
                        >
                            {Array.from({ length: 24 }, (_,i) => {
                                const hr = i.toString().padStart(2,"0");
                                return (
                                    <option key = {hr} value = {hr}>
                                        {hr}
                                    </option>
                                );
                            })}
                        </select>
                        {/* separator : */}
                        <span className="text-white font-bold text-2xl"> : </span>
                        {/* Leaving min */}
                        <select
                            name="min"
                            className="px-4 py-2 rounded text-black w-1/2 bg-white outline-none focus:ring-4 focus:ring-searchbutton"
                        >
                            {["00", "15", "30", "45"].map((min) => (
                                <option key = {min} value = {min}>
                                    {min}
                                </option>
                            ))}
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