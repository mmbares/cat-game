/* The numbers behind the level design guide. They hold for every level; rules.js holds what is special about one level. */
module.exports = {
  /* How hard the required route may be. gap and high are shares of the most the cat can do, press is how many sixtieths of a second
     you have to press jump, fall is the most seconds a fall may cost. Starting values: change them after watching people play. */
  steps: {
    1: { name: 'Learn', gap: .50, high: .70, press: 15, fall: 5 },
    2: { name: 'Practice', gap: .65, high: .80, press: 10, fall: 10 },
    3: { name: 'Combine', gap: .75, high: .90, press: 7, fall: 15 },
    4: { name: 'Expert (never on the required route)', gap: .85, high: .95, press: 4, fall: 60 }
  },
  /* One new move per level, in this order. Breakable shelves come along with bouncing, because they need no new skill. A level may use what it teaches and everything taught before it. */
  ladder: [
    { level: 'Breakfast time', teaches: 'jump', step: 1 }, { level: 'Out the window', teaches: 'windows', step: 1 }, { level: 'Curtain call', teaches: 'climb', step: 2 },
    /* 7 has no name yet: put the real name here when the level gets one */
    { level: 'Behind the walls', teaches: 'squeeze', step: 2 }, { level: 'The hollow house', teaches: 'knock it into place', step: 2 }, { level: 'The box in the window', teaches: ['bounce', 'breakable shelf'], step: 2 }, { level: 'Level 7', teaches: 'wall kick', step: 3 },
    { level: 'Over the rooftops', teaches: null, step: 3 }
  ],
  see: { below: 140, wide: 160 }     // the screen shows this far below the cat; a longer drop needs a landing at least this wide
};
