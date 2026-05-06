"use client"
import React from 'react'
import RouteSearch from '@/components/routeSearch'

const Home = () => {

  function handleSearch(start: string, end:string, leavingTime:string){
    console.log("Search route: ", start, end, leavingTime);
  }

  return (
    <main className='flex min-h-screen items-center justify-center'>
      <RouteSearch onSearch={handleSearch} />
    </main>
  );
}

export default Home