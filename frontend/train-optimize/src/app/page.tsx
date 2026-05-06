"use client"
import React from 'react'
import RouteSearch from '@/components/routeSearch'
import { useRouter } from "next/navigation";

const Home = () => {

  const router = useRouter();

  function handleSearch(start: string, end:string, leavingTime:string){
    
    router.push(`/routeResult/${encodeURIComponent(start)}/${encodeURIComponent(end)}/${encodeURIComponent(leavingTime)}`);
    console.log("Search route: ", start, end, leavingTime);
  }

  return (
    <main className='flex min-h-screen items-center justify-center'>
      <RouteSearch />
    </main>
  );
}

export default Home