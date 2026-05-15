import type { RouteNode } from "@/types/route";

export function formatRoute(route: any[]): RouteNode[]{
    return route.map((station) => ({
        crs: station.crs,
        name:station.name,
        lat: station.lat,
        lon: station.lon
    }));
}

export function isValidRoute(route: any): route is any [] {
    return Array.isArray(route);
}