/**
 * ShowBrain MVP — Max for Live [js] helper
 * MIDI note numbers aligned with docs/synido-c16-map.md / m4l/c16_midi.py
 *
 * Load via [js showbrain.js] inside ShowBrain_MVP.amxd
 *
 * Messages: mute, dice, commit, skip, panic, profile, settable, note
 * Outlets:
 *   0: scene index to fire (int), or -1
 *   1: status string
 *   2: bang for stop_all_clips (panic)
 */

autowatch = 1;
inlets = 1;
outlets = 3;

// C16 CUSTOM PAD BANK B / A (channel 1 note numbers)
var NOTE_DICE = 60;
var NOTE_COMMIT = 61;
var NOTE_SKIP = 62;
var NOTE_UNDO = 63;
var NOTE_PANIC = 47;
var NOTE_SAFE_HOME = 44;

var muted = 1; // default AI MUTE on
var pending = -1;
var profile = "club";
var palette = [8, 9, 10, 11, 12, 13, 14, 15]; // Live scenes 9–16
var cursor = 0;

function mute(v) {
  muted = v ? 1 : 0;
  outlet(1, "mute " + muted);
}

function profile(name) {
  profile = String(name);
  cursor = 0;
  pending = -1;
  outlet(1, "profile " + profile);
}

function settable() {
  palette = arrayfromargs(arguments);
  cursor = 0;
  outlet(1, "table " + palette.length);
}

function dice() {
  if (muted) {
    outlet(1, "dice blocked (muted)");
    return;
  }
  if (!palette.length) {
    outlet(1, "dice empty table");
    return;
  }
  pending = palette[cursor % palette.length];
  cursor += 1;
  // Never allow SAFE indices 0–7
  if (pending >= 0 && pending < 8) {
    outlet(1, "refusing SAFE scene " + pending);
    pending = -1;
    return;
  }
  outlet(1, "suggest scene_index " + pending + " (Live scene " + (pending + 1) + ")");
}

function commit() {
  if (muted) {
    outlet(1, "commit blocked (muted)");
    return;
  }
  if (pending < 0) {
    outlet(1, "commit nothing pending — dice first");
    return;
  }
  if (pending < 8) {
    outlet(1, "refusing commit SAFE");
    pending = -1;
    return;
  }
  outlet(0, pending);
  outlet(1, "commit fire " + pending);
}

function skip() {
  pending = -1;
  outlet(1, "skip");
}

function panic() {
  outlet(2, "bang");
  outlet(0, 0); // SAFE scene 1
  pending = -1;
  outlet(1, "panic");
}

/** Optional: route raw note numbers from [notein] */
function note(n) {
  n = parseInt(n, 10);
  if (n === NOTE_DICE) dice();
  else if (n === NOTE_COMMIT) commit();
  else if (n === NOTE_SKIP) skip();
  else if (n === NOTE_UNDO) {
    pending = -1;
    outlet(1, "undo");
  } else if (n === NOTE_PANIC || n === NOTE_SAFE_HOME) panic();
}
