import { existsSync } from 'fs';
import { join, dirname } from 'path';

/**
 * Finds the project root by looking for a marker file (e.g., AGENTS.md or agents folder)
 * starting from the current directory and moving up.
 */
export function findProjectRoot(startDir: string = process.cwd()): string {
    let currentDir = startDir;

    while (currentDir !== dirname(currentDir)) {
        // Look for markers that identify the project root
        if (existsSync(join(currentDir, 'AGENTS.md')) || existsSync(join(currentDir, 'agents'))) {
            return currentDir;
        }
        currentDir = dirname(currentDir);
    }

    // Fallback to CWD if no root found
    return process.cwd();
}
