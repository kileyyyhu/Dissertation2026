"use client"
import React from 'react'
import RouteSearch from '@/components/routeSearch'
import { useRouter } from "next/navigation";

const Home = () => {
  
  const router = useRouter();

  function handleSearch(start: string, end:string, scenario:string){
    
    router.push(`/routeResult/${encodeURIComponent(start)}/${encodeURIComponent(end)}?scenario=${scenario}`);
    console.log("Search route: ", start, end, scenario);
  }

  return (
    <main className='flex min-h-screen items-center justify-center'>
      <RouteSearch />
    </main>
  );
}

export default Home