export type ColorKey =
  | "lilac"
  | "peach"
  | "butter"
  | "sage"
  | "rose"
  | "brown"
  | "clay";

export type Importance = "must" | "imp" | "norm";

export interface UserState {
  name: string;
  level: number;
  stage: string;
  daysWithTuan: number;
  avatar?: string;
}

export interface Exam {
  id: string;
  name: string;
  examDate: string; // ISO yyyy-mm-dd
  note: string;
}

export interface ReferenceSubject {
  id: string;
  name: string;
  course: string;
  durationPerLesson: string;
  total: string;
  dailyQuota: string;
  bank: string;
  color: ColorKey;
}

export interface Resource {
  id: string;
  name: string;
  time: string;
  sub: string;
  color: ColorKey;
  official: boolean;
  remind: boolean;
}

export interface BigNode {
  id: string;
  name: string;
  date: string;
  note: string;
  importance: Importance;
  reminderOn: boolean;
}

export interface SmallNode {
  id: string;
  deadline: string;
  name: string;
  risk: string;
  importance: Importance;
  locked: boolean;
}

export interface DayPlanItem {
  id: string;
  time: string;
  name: string;
  importance: Importance;
  done: boolean;
}

export interface WeekPlanItem {
  id: string;
  deadline: string;
  name: string;
  importance: Importance;
}

export interface MonthPlan {
  id: string;
  name: string;
  goal: string;
  importance: Importance;
}

export type MemoLineType = "ok" | "warn" | "normal" | "cmp";
export interface MemoLine {
  type: MemoLineType;
  text: string;
}
export interface Memo {
  id: string;
  cat: string; // 复盘 | 风险 | 计划 | 提醒 | 亮点
  date: string;
  title: string;
  body: MemoLine[];
  link: string;
  pinned: boolean;
}

export interface TimeBlock {
  id: string;
  kind: "plan" | "actual";
  time: string;
  label: string;
  color: ColorKey;
  done: boolean;
  custom: boolean;
  review?: string;
}

export interface ProjectSub {
  id: string;
  name: string;
  more: boolean;
}
export interface Project {
  id: string;
  name: string;
  color: ColorKey;
  subs: ProjectSub[];
}

export interface Tag {
  id: string;
  name: string;
}

export type AIMode = "demo" | "own";
export interface AIConfig {
  mode: AIMode;
  provider: string;
  key: string;
}

export interface Settings {
  reminderEnabled: boolean;
  reminderLevel: string;
  privacySleep: boolean;
  theme: string;
}

export interface FocusSession {
  taskId: string | null;
  taskName: string;
  startedAt: number | null;
  durationMs: number;
  remainingMs: number;
  running: boolean;
}

export interface PlanEntry {
  id: string;
  time: string;
  label: string;
  color: ColorKey;
  checked: boolean;
}

export interface ChatMsg {
  id: string;
  role: "me" | "ai";
  text: string;
}

export interface AppData {
  user: UserState;
  exams: Exam[];
  reference: ReferenceSubject[];
  resources: Resource[];
  bigNodes: BigNode[];
  smallNodes: SmallNode[];
  dayPlan: DayPlanItem[];
  weekPlan: WeekPlanItem[];
  monthPlan: MonthPlan[];
  memos: Memo[];
  blocks: TimeBlock[];
  projects: Project[];
  tags: Tag[];
  ai: AIConfig;
  settings: Settings;
  focus: FocusSession;
}
