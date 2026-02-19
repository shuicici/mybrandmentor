import chalk from 'chalk';
import { readdirSync, readFileSync } from 'fs';
import { join } from 'path';
import { findProjectRoot } from '../utils/paths.js';

export const stateCommand = (program: any) => {
    const state = program.command('state').description('Inspect system signals, hypotheses, and decisions');

    const categories = {
        signals: 'state/signals',
        hypotheses: 'state/hypotheses',
        decisions: 'state/decisions'
    };

    Object.entries(categories).forEach(([name, path]) => {
        state
            .command(name)
            .description(`View latest ${name}`)
            .option('-l, --latest', 'Show only the most recent entry', true)
            .action((options: any) => {
                const root = findProjectRoot();
                const fullPath = join(root, path);
                try {
                    const files = readdirSync(fullPath)
                        .filter(f => f.endsWith('.json'))
                        .sort()
                        .reverse();

                    if (files.length === 0) {
                        console.log(chalk.yellow(`No ${name} found.`));
                        return;
                    }

                    console.log(chalk.magenta(`\n🧠 Latest ${name}:`));

                    const filesToShow = options.latest ? [files[0]] : files;

                    filesToShow.forEach(file => {
                        const content = JSON.parse(readFileSync(join(fullPath, file), 'utf8'));
                        console.log(chalk.cyan(`\n-- ${file} --`));
                        console.log(JSON.stringify(content, null, 2));
                    });
                } catch (err) {
                    console.error(chalk.red(`Error reading ${name}: ${err}`));
                }
            });
    });
};
