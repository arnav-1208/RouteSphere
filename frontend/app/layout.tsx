import './globals.css';
import type { Metadata } from 'next';
import { Shell } from '@/components/Shell';
export const metadata:Metadata={title:'RouteSphere | Logistics Control Center',description:'Fleet, shipment, dispatch and real-time delivery tracking platform'};
export default function RootLayout({children}:{children:React.ReactNode}){return <html lang="en"><body><Shell>{children}</Shell></body></html>}
