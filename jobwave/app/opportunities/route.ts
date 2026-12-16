import {renderHub,serviceHubs} from '../service-hubs';
export const dynamic='force-dynamic';
export function GET(request:Request){return renderHub(request,serviceHubs.information)}
