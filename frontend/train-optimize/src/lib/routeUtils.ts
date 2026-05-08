export type RouteNode = {
    name: string;
};

export function formatRoute(route: string[]): RouteNode[]{
    return route.map((station) => ({
        name:station
    }));
}

export function isValidRoute(route: any): route is string [] {
    return Array.isArray(route) && route.every(r => typeof r === "string");
}