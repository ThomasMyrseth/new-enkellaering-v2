"use client"
import { useRouter } from "next/navigation"
import { useEffect } from "react"
import React from "react"

import { logOut } from "@/lib/kurs"

export default function LogoutPage() {
    const router = useRouter()
    useEffect(() => {
        logOut().then(() => router.push('/'))
    }, [router])

    return(<p>Logger ut...</p>)
}
