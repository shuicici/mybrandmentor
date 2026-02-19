import { spawn } from 'child_process';
import chalk from 'chalk';
import { join } from 'path';
import { findProjectRoot } from '../utils/paths.js';

export const agentsCommand = (program: any) => {
    const agents = program.command('agents').description('Manage and run MAS agents');

    agents
        .command('list')
        .description('List all available agents')
        .action(() => {
            console.log(chalk.blue('\n🤖 Available MAS Agents:'));
            console.log(`- ${chalk.cyan('scout')}: Ingests market signals`);
            console.log(`- ${chalk.cyan('operator')}: Translates signals to hypotheses`);
            console.log(`- ${chalk.cyan('steward')}: Grounds hypotheses into decisions`);
            console.log(`- ${chalk.cyan('reporter')}: Generates daily work reports`);
        });

    agents
        .command('run <agent>')
        .description('Run a specific agent')
        .action((agent: string) => {
            const validAgents = ['scout', 'operator', 'steward', 'reporter'];
            if (!validAgents.includes(agent)) {
                console.error(chalk.red(`Error: Unknown agent "${agent}"`));
                process.exit(1);
            }

            console.log(chalk.yellow(`🚀 Starting ${agent} agent...\n`));

            const root = findProjectRoot();
            const agentPath = join(root, 'agents', `${agent}_agent.py`);
            const pythonProcess = spawn('python3', [agentPath], {
                stdio: 'inherit'
            });

            pythonProcess.on('close', (code) => {
                if (code === 0) {
                    console.log(chalk.green(`\n✅ ${agent} agent completed successfully.`));
                } else {
                    console.log(chalk.red(`\n❌ ${agent} agent failed with exit code ${code}.`));
                }
            });
        });
};
