import { useEffect, useState } from "react";
import Admin from "./components/Admin";
import AnnouncementBar from "./components/AnnouncementBar";
import Benefits from "./components/Benefits";
import Bundles from "./components/Bundles";
import DeliveryPolicy from "./components/DeliveryPolicy";
import Faq from "./components/Faq";
import FinalCta from "./components/FinalCta";
import Footer from "./components/Footer";
import Hero from "./components/Hero";
import HowToUse from "./components/HowToUse";
import Ingredients from "./components/Ingredients";
import Navbar from "./components/Navbar";
import OrderForm from "./components/OrderForm";
import Reveal from "./components/Reveal";
import WhatsAppFloat from "./components/WhatsAppFloat";
import type { BottleSize } from "./lib/supabase";

export default function App() {
  const [route, setRoute] = useState(window.location.hash);
  // One shared bottle-size selection for the Bundles section and the order
  // form, so "Order Now" from a 150 ml bundle lands on the form with 150 ml
  // already selected.
  const [size, setSize] = useState<BottleSize>("120ml");

  useEffect(() => {
    const onHash = () => setRoute(window.location.hash);
    window.addEventListener("hashchange", onHash);
    return () => window.removeEventListener("hashchange", onHash);
  }, []);

  if (route === "#/admin") {
    return (
      <div className="min-h-screen bg-[#faf7f1]">
        <Navbar />
        <Admin />
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-[#faf7f1]">
      <AnnouncementBar />
      <Navbar />
      <main>
        <Reveal><Hero /></Reveal>
        <Reveal><Benefits /></Reveal>
        <Reveal><Bundles size={size} onSizeChange={setSize} /></Reveal>
        <Reveal><OrderForm size={size} onSizeChange={setSize} /></Reveal>
        <Reveal><Faq /></Reveal>
        <Reveal><Ingredients /></Reveal>
        <Reveal><HowToUse /></Reveal>
        <Reveal><DeliveryPolicy /></Reveal>
        <Reveal><FinalCta /></Reveal>
      </main>
      <Footer />
      <WhatsAppFloat />
    </div>
  );
}
