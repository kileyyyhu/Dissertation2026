export type RouteNode = {
    crs:string;
    name: string;
    lat: number;
    lon: number;
};

export type WeatherInfo = {
    condition?: string;
    temperature?: number;
    risk_level?: number;
};

export type RouteNodeWithWeatherInfo = RouteNode & {
    weather?: WeatherInfo;
};