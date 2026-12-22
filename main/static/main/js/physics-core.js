/* Reusable PhySim physics primitives for future simulations. */
window.PhySimPhysics = {
  Vector2: class { constructor(x=0,y=0){this.x=x;this.y=y} add(v){return new this.constructor(this.x+v.x,this.y+v.y)} sub(v){return new this.constructor(this.x-v.x,this.y-v.y)} scale(k){return new this.constructor(this.x*k,this.y*k)} mag(){return Math.hypot(this.x,this.y)} normalize(){const m=this.mag()||1;return this.scale(1/m)} },
  clamp(value,min,max){return Math.min(max,Math.max(min,value));},
  energy(mass,speed,height=0,g=9.81){return .5*mass*speed*speed+mass*g*height;},
  RingBuffer: class { constructor(max=300){this.max=max;this.items=[]} push(v){this.items.push(v);if(this.items.length>this.max)this.items.shift()} clear(){this.items=[]} get length(){return this.items.length} }
};
