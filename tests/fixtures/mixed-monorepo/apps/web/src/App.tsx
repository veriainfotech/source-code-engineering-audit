import {useEffect, useState} from 'react';

export function App() {
    const [a, setA] = useState<any>(null);
    const [b, setB] = useState<any>(null);
    const [c, setC] = useState<any>(null);
    useEffect(() => {
        fetch('/api/orders').then((r) => r.json()).then(setA);
        fetch('/api/users').then((r) => r.json()).then(setB);
        fetch('https://api.stripe.example/v1/charges').then((r) => r.json()).then(setC);
    }, []);
    const total = (a ?? []).reduce((s: number, o: any) => s + o.price * 1.2, 0);
    return <div style={{color: 'red'}}>{total}{JSON.stringify(b)}{JSON.stringify(c)}</div>;
}
