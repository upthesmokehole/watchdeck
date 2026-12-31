/**
 * What the Kodi add-ons are called. A fork needs IDs of its own: Kodi tells
 * add-ons apart by ID alone, so with the same one an update from the original
 * would replace the fork's version.
 *
 * The files in kodi-addon/ and kodi-repository/ keep the original names, and
 * the build swaps in the ones from kodi-fork.json. That keeps those files the
 * same as the original's, so syncing with it doesn't clash. Without
 * kodi-fork.json, everything is built under the original names.
 *
 * src/lib/server/kodi.ts (HELPER_IDS) lists the service IDs too: Play has to
 * find whichever one is on the box.
 */
import { existsSync, readFileSync } from 'node:fs';
import path from 'node:path';

const ORIGINAL = {
	serviceId: 'service.watchdeck',
	serviceName: 'Watchdeck',
	repositoryId: 'repository.watchdeck',
	repositoryName: 'Watchdeck repository',
	provider: 'aLderzz',
	source: 'https://github.com/aLderzz/watchdeck'
};

const file = path.resolve(import.meta.dirname, '..', 'kodi-fork.json');
export const names = {
	...ORIGINAL,
	...(existsSync(file) ? JSON.parse(readFileSync(file, 'utf8')) : {})
};

/** One of the add-on's text files with this copy's names in it. */
export function rename(text) {
	return text
		.replaceAll(ORIGINAL.serviceId, names.serviceId)
		.replaceAll(ORIGINAL.repositoryId, names.repositoryId)
		.replaceAll(`name="${ORIGINAL.serviceName}"`, `name="${names.serviceName}"`)
		.replaceAll(`name="${ORIGINAL.repositoryName}"`, `name="${names.repositoryName}"`)
		.replaceAll(`provider-name="${ORIGINAL.provider}"`, `provider-name="${names.provider}"`)
		.replaceAll(`<source>${ORIGINAL.source}</source>`, `<source>${names.source}</source>`);
}
