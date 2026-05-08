'use client';

type RouteNode = {
    name: string;
};

type RouteOptimizeResultProps = {
    route: RouteNode[];
    onFindAlternative: () => void;
};


export default function RouteOptimizeResult({route, onFindAlternative}:RouteOptimizeResultProps){
    return(
        <div className="flex justify-center items-center w-full">

            {/* Optimize Card */}
            <div className="bg-cardbackground p-8 rounded-2xl w-full max-w-md text-white">
                {/* Title */}
                <h1 className="text-white text-2xl mb-6 font-bold">Route optimization result</h1>
                <p className="text-white text-2xl mb-6 font-bold">Test message1</p>
                <p className="text-white text-2xl mb-6 font-bold">Test weather message2</p>

                {/* Route display */}
                <div className="mb-6">
                    <p className="text-sm font-semibold mb-2">Route</p>

                    <div className="flex flex-col items-start gap-1 text-lg font-bold">
                        {route.map((node,index) => (
                            <div key={index} className="flex flex-col items-start">
                                <span>{node.name}</span>
                                {index !== route.length-1 && (
                                    <span className="text-white font-bold ml-1">
                                        →
                                    </span>
                                )}
                            </div>
                        ))}
                    </div>
                </div>
                <button 
                    className="bg-searchbutton text-white font-semibold py-2 rounded w-full"
                    onClick={onFindAlternative}
                >
                    Find alternative routes
                </button>
            </div>
        </div>
    )
}