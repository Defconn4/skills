import { test } from 'node:test'
import assert from 'node:assert/strict'
import {
  ELM, BAY, posters, state, showsAt, mayReserveRushSlot, uploadProof, confirmOrder
} from './studio.mjs'

test('only the first print shop can help before work begins', () => {
  assert.equal(showsAt(posters.Fern, ELM), true)
  assert.equal(showsAt(posters.Fern, BAY), false)
  assert.equal(showsAt(posters.Moon, ELM), false)
  assert.equal(showsAt(posters.Hill, ELM), false)
  assert.equal(showsAt({ ...posters.Fern, retired: true }, ELM), false)
  assert.equal(showsAt({ ...posters.Fern, work: { [BAY]: state.queued } }, ELM), false)
})

test('a saved proof ends early help but existing work stays visible', () => {
  const stored = uploadProof(posters.Fern)
  assert.equal(showsAt(stored, ELM), false)
  assert.equal(showsAt(posters.Rain, ELM), false)
  assert.equal(showsAt(posters.Lake, ELM), true)
  const confirmed = confirmOrder(stored)
  assert.equal(showsAt(confirmed, ELM), true)
  assert.equal(showsAt(confirmed, BAY), false)
  assert.deepEqual(confirmed.work, { [ELM]: state.queued })
})

test('rush slots depend on the requesting shop’s work state', () => {
  const samePoster = { ...posters.Lake, work: { [BAY]: state.pressCheck, [ELM]: state.queued } }
  assert.equal(mayReserveRushSlot(samePoster, BAY), true)
  assert.equal(mayReserveRushSlot(samePoster, ELM), false)
  assert.equal(mayReserveRushSlot(posters.Lake, ELM), true)
  assert.equal(mayReserveRushSlot({ ...posters.Lake, work: { [ELM]: state.paused } }, ELM), false)
})
