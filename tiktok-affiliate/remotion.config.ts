import {Config} from '@remotion/cli/config';

// Kod template ada dalam /templates
Config.setEntryPoint('./templates/index.ts');
// /products, /clips dan /audio disalin ke /public oleh scripts/sync-public.mjs
Config.setPublicDir('./public');
Config.setVideoImageFormat('jpeg');
Config.setOverwriteOutput(true);
