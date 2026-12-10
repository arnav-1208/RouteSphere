import {canTransitionShipment} from '../src/services/shipmentStatus';
describe('shipment status state machine',()=>{
 test('allows valid dispatch and delivery progression',()=>{expect(canTransitionShipment('Pending','Dispatched')).toBe(true);expect(canTransitionShipment('Dispatched','In Transit')).toBe(true);expect(canTransitionShipment('In Transit','Delivered')).toBe(true)});
 test('rejects skipping required dispatch state',()=>{expect(canTransitionShipment('Pending','Delivered')).toBe(false)});
 test('delivered shipments are terminal',()=>{expect(canTransitionShipment('Delivered','In Transit')).toBe(false)});
 test('same status is idempotent',()=>{expect(canTransitionShipment('In Transit','In Transit')).toBe(true)});
});
