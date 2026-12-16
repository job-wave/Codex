// Response headers applied to every response the worker returns.
// No Content-Security-Policy and no frame restriction yet: pages carry inline scripts/styles, the host
// injects its own tags, and the site builder previews pages in a frame. Both need their own pass.
export const securityHeaders:Record<string,string>={
 'Strict-Transport-Security':'max-age=31536000',
 'X-Content-Type-Options':'nosniff',
 'Referrer-Policy':'strict-origin-when-cross-origin',
 // Microphone stays available to this site for interview practice recording.
 'Permissions-Policy':'camera=(), geolocation=(), payment=(), usb=(), microphone=(self)',
};
export function withSecurityHeaders(response:Response){
 const headers=new Headers(response.headers);
 for(const [name,value] of Object.entries(securityHeaders))if(!headers.has(name))headers.set(name,value);
 return new Response(response.body,{status:response.status,statusText:response.statusText,headers});
}
