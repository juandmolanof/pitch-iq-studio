import { footballAdapter } from './football.js';
import { basketballAdapter } from './basketball.js';
import { americanFootballAdapter } from './american-football.js';
import { formula1Adapter } from './formula-1.js';
import { tennisAdapter } from './tennis.js';
import {
  iceHockeyAdapter,
  baseballAdapter,
  rugbyAdapter,
  volleyballAdapter
} from './scaffolds.js';

export const SPORT_ADAPTERS = {
  football: footballAdapter,
  soccer: footballAdapter,
  basketball: basketballAdapter,
  american_football: americanFootballAdapter,
  formula_1: formula1Adapter,
  motorsport: formula1Adapter,
  tennis: tennisAdapter,
  ice_hockey: iceHockeyAdapter,
  baseball: baseballAdapter,
  rugby: rugbyAdapter,
  volleyball: volleyballAdapter
};

export function getSportAdapter(sportName) {
  const key = String(sportName || 'football').toLowerCase().trim();
  const adapter = SPORT_ADAPTERS[key];
  if (!adapter) {
    throw new Error(`Unsupported sport adapter: "${sportName}". Registered: ${Object.keys(SPORT_ADAPTERS).join(', ')}`);
  }
  return adapter;
}
