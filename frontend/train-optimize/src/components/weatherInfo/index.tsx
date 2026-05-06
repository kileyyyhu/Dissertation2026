'use client';

export default function WeatherInfo(){
    return(
        <div className="flex justify-center items-center w-full">
            
            {/* Weather Card */}
            <div className="bg-cardbackground p-8 rounded-2xl w-full max-w-md text-white">
                {/* Title */}
                <h2 className="text-white text-2xl mb-6 font-bold">Weather Info</h2>

                {/* Location Temperature */}
                <div className="flex items-center justify-between">
                    {/* Text */}
                    <p className="text-3xl text-white font-bold">Test weather</p>
                </div>

                {/* Weather Icon */}
                <div></div>


            </div>
        </div>
    )
}