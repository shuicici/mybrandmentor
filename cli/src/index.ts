#!/usr/bin/env node
import { Command } from 'commander';
import { readFileSync } from 'fs';
import { join, dirname } from 'path';
import { fileURLToPath } from 'url';
import { agentsCommand } from './commands/agents.js';
import { stateCommand } from './commands/state.js';
import { hubCommand } from './commands/hub.js';

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);

const pkgPath = join(__dirname, '../package.json');
const pkg = JSON.parse(readFileSync(pkgPath, 'utf8'));

const program = new Command();

program
    .name('mbm')
    .description('MyBrandMentor CLI - AI Product Manager Assistant')
    .version(pkg.version);

// Register commands
agentsCommand(program);
stateCommand(program);
hubCommand(program);

program.parse();
