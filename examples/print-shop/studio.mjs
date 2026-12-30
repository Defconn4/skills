import { pathToFileURL } from 'node:url'

// A self-contained model for the worked dialogue. All names and data are fictional.
export const ELM = 'Elm Print'
export const BAY = 'Bay Print'
export const phase = { setup: 'Setup', printing: 'Production' }
export const state = {
  idle: 'Idle', queued: 'Queued', proofing: 'Proofing',
  pressCheck: 'Press check', paused: 'Paused'
}

export const posters = {
  Fern: { shops: [ELM, BAY], phase: phase.setup, work: {}, hasProof: false },
  Lake: { shops: [BAY, ELM], phase: phase.printing, work: { [ELM]: state.proofing }, hasProof: true },
  Rain: { shops: [ELM, BAY], phase: phase.setup, work: {}, hasProof: true },
  Moon: { shops: [BAY, ELM], phase: phase.setup, work: {}, hasProof: false },
  Hill: { shops: [], phase: phase.setup, work: {}, hasProof: false }
}

export function showsAt(poster, shop) {
  if (poster.retired) return false
  const alreadyListed = (poster.work[shop] ?? state.idle) !== state.idle
  const early = poster.phase === phase.setup && poster.shops[0] === shop
  if (!(alreadyListed || early)) return false

  // Only the first print shop may help with missing proofs before work begins.
  const workStarted = Object.values(poster.work).some(value => value !== state.idle)
  if (!alreadyListed && (poster.hasProof || workStarted)) return false
  return true
}

export function mayReserveRushSlot(poster, shop) {
  return [state.proofing, state.pressCheck].includes(poster.work[shop])
}

// Storing a proof and authorizing production are separate choices for the designer.
export function uploadProof(poster) {
  return { ...poster, hasProof: true }
}

export function confirmOrder(poster) {
  const first = poster.shops[0]
  if (poster.retired || !poster.hasProof || !first || poster.phase !== phase.setup) return poster
  if (Object.values(poster.work).some(value => value !== state.idle)) return poster
  return { ...poster, phase: phase.printing, work: { ...poster.work, [first]: state.queued } }
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const stored = uploadProof(posters.Fern)
  const confirmed = confirmOrder(stored)
  console.table(Object.entries({ original: posters.Fern, stored, confirmed }).map(([event, p]) => ({
    event,
    'has proof': p.hasProof,
    'poster phase': p.phase,
    'work state at Elm Print': p.work[ELM] ?? state.idle,
    'visible at Elm Print': showsAt(p, ELM),
    'visible at Bay Print': showsAt(p, BAY)
  })))
}
