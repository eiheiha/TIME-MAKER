"use client";

import { create } from "zustand";
import { persist, createJSONStorage } from "zustand/middleware";
import type {
  AppData,
  AIConfig,
  ChatMsg,
  DayPlanItem,
  Memo,
  MemoLine,
  PlanEntry,
  ReferenceSubject,
  Resource,
  Settings,
  UserState,
} from "./types";
import { seedData } from "./seed";
import { uid } from "./calc";

type SheetName = "start" | "ai" | null;

interface DialogState {
  open: boolean;
  type: "prompt" | "confirm";
  title: string;
  placeholder?: string;
  defaultValue?: string;
  confirmText: string;
  cancelText: string;
}

interface UIState {
  sheet: SheetName;
  dialog: DialogState;
  planTab: "ref" | "res" | "node" | "plan";
  memoFilter: string;
  selectedSubId: string | null;
  selectedTagIds: string[];
  aiUploaded: boolean;
  aiAttachment: { name: string; sub: string } | null;
  aiEntries: PlanEntry[];
  aiMessages: ChatMsg[];
  aiThinking: boolean;
  aiResult: string | null;
  reviewOpen: string | null;
  meSheet: string | null;
  toast: string | null;
}

interface Actions {
  setUser: (patch: Partial<UserState>) => void;
  setSheet: (s: SheetName) => void;
  showToast: (msg: string) => void;
  setPlanTab: (t: UIState["planTab"]) => void;
  setMemoFilter: (c: string) => void;
  selectSub: (id: string) => void;
  renameProject: (id: string, name: string) => void;
  addTag: (name: string) => void;
  toggleBlockDone: (id: string) => void;
  toggleDayPlanDone: (id: string) => void;
  updateReference: (id: string, patch: Partial<ReferenceSubject>) => void;
  updateResource: (id: string, patch: Partial<Resource>) => void;
  toggleResourceRemind: (id: string) => void;
  addMemo: (m: Omit<Memo, "id">) => void;
  updateMemo: (id: string, patch: Partial<Memo>) => void;
  deleteMemo: (id: string) => void;
  toggleMemoPin: (id: string) => void;
  toggleTag: (id: string) => void;
  removeTag: (id: string) => void;
  prompt: (opts: {
    title: string;
    placeholder?: string;
    defaultValue?: string;
    confirmText?: string;
  }) => Promise<string | null>;
  confirm: (opts: {
    title: string;
    confirmText?: string;
    cancelText?: string;
  }) => Promise<boolean>;
  closeDialog: (value: string | null) => void;
  startRecording: () => void;
  setAIMode: (mode: AIConfig["mode"]) => void;
  setAIProvider: (p: string) => void;
  setAIKey: (k: string) => void;
  uploadAIFile: (name: string) => void;
  removeAIAttachment: () => void;
  toggleAIEntry: (id: string) => void;
  addAIChat: (text: string) => void;
  addAIReply: (text: string) => void;
  showAIResult: (text: string) => void;
  closeAIResult: () => void;
  openReview: (id: string) => void;
  closeReview: () => void;
  saveReview: (id: string, text: string) => void;
  openMeSheet: (name: string) => void;
  closeMeSheet: () => void;
  addReference: (r: Omit<ReferenceSubject, "id">) => void;
  removeReference: (id: string) => void;
  addResource: (r: Omit<Resource, "id">) => void;
  addAIPlan: () => void;
  focusStart: (taskName: string, minutes: number) => void;
  focusPause: () => void;
  focusResume: () => void;
  focusEnd: () => void;
  focusTick: () => void;
  recoverFocus: () => void;
  setSettings: (patch: Partial<Settings>) => void;
  exportData: () => string;
  importData: (json: string) => { ok: boolean; error?: string };
  resetData: () => void;
}

export type StoreState = AppData & UIState & Actions;

const DATA_KEYS: (keyof AppData)[] = [
  "user", "exams", "reference", "resources", "bigNodes", "smallNodes",
  "dayPlan", "weekPlan", "monthPlan", "memos", "blocks", "projects",
  "tags", "ai", "settings", "focus",
];

let toastTimer: ReturnType<typeof setTimeout> | null = null;
let dialogResolver: ((v: string | null) => void) | null = null;

const initialUI: UIState = {
  sheet: null,
  dialog: { open: false, type: "prompt", title: "", confirmText: "确定", cancelText: "取消" },
  planTab: "ref",
  memoFilter: "all",
  selectedSubId: "ps2",
  selectedTagIds: ["t1", "t2"],
  aiUploaded: false,
  aiAttachment: null,
  aiEntries: [
    { id: "ae1", time: "09:00", label: "背单词 · 1h00m", color: "lilac", checked: true },
    { id: "ae2", time: "14:00", label: "写论文 · 2h00m", color: "peach", checked: true },
    { id: "ae3", time: "20:00", label: "跑步 · 40m", color: "sage", checked: true },
  ],
  aiMessages: [
    { id: "cm1", role: "me", text: "明早9点背单词1小时，下午写论文2小时，晚上8点跑步40分钟" },
    { id: "cm2", role: "ai", text: "识别到 3 条，确认就加入计划 👇（没识别对的，点右侧 ✓ 可去掉）" },
  ],
  aiThinking: false,
  aiResult: null,
  reviewOpen: null,
  meSheet: null,
  toast: null,
};

export const useStore = create<StoreState>()(
  persist(
    (set, get) => ({
      ...seedData(),
      ...initialUI,

      setUser: (patch) => set((s) => ({ user: { ...s.user, ...patch } })),
      setSheet: (sheet) => set({ sheet }),
      showToast: (msg) => {
        set({ toast: msg });
        if (toastTimer) clearTimeout(toastTimer);
        toastTimer = setTimeout(() => set({ toast: null }), 1700);
      },
      setPlanTab: (planTab) => set({ planTab }),
      setMemoFilter: (memoFilter) => set({ memoFilter }),

      toggleBlockDone: (id) =>
        set((s) => ({
          blocks: s.blocks.map((b) =>
            b.id === id && b.kind === "actual" ? { ...b, done: !b.done } : b
          ),
        })),

      toggleDayPlanDone: (id) =>
        set((s) => ({
          dayPlan: s.dayPlan.map((d: DayPlanItem) =>
            d.id === id ? { ...d, done: !d.done } : d
          ),
        })),

      updateReference: (id, patch) =>
        set((s) => ({
          reference: s.reference.map((r) => (r.id === id ? { ...r, ...patch } : r)),
        })),

      updateResource: (id, patch) =>
        set((s) => ({
          resources: s.resources.map((r) => (r.id === id ? { ...r, ...patch } : r)),
        })),

      toggleResourceRemind: (id) =>
        set((s) => ({
          resources: s.resources.map((r) =>
            r.id === id ? { ...r, remind: !r.remind } : r
          ),
        })),

      addMemo: (m) =>
        set((s) => ({ memos: [{ ...m, id: uid("m") }, ...s.memos] })),

      updateMemo: (id, patch) =>
        set((s) => ({
          memos: s.memos.map((m) => (m.id === id ? { ...m, ...patch } : m)),
        })),

      deleteMemo: (id) =>
        set((s) => ({ memos: s.memos.filter((m) => m.id !== id) })),

      toggleMemoPin: (id) =>
        set((s) => ({
          memos: s.memos.map((m) => (m.id === id ? { ...m, pinned: !m.pinned } : m)),
        })),

      selectSub: (id) => set({ selectedSubId: id }),
      renameProject: (id, name) =>
        set((s) => ({
          projects: s.projects.map((p) =>
            p.id === id && name.trim() ? { ...p, name: name.trim() } : p
          ),
        })),
      addTag: (name) =>
        set((s) => {
          const n = name.trim();
          if (!n || s.tags.some((t) => t.name === n)) return {};
          return { tags: [...s.tags, { id: uid("t"), name: n }] };
        }),
      toggleTag: (id) =>
        set((s) => ({
          selectedTagIds: s.selectedTagIds.includes(id)
            ? s.selectedTagIds.filter((x) => x !== id)
            : [...s.selectedTagIds, id],
        })),

      removeTag: (id) =>
        set((s) => ({
          tags: s.tags.filter((t) => t.id !== id),
          selectedTagIds: s.selectedTagIds.filter((x) => x !== id),
        })),

      prompt: (opts) =>
        new Promise<string | null>((resolve) => {
          dialogResolver = resolve;
          set({
            dialog: {
              open: true,
              type: "prompt",
              title: opts.title,
              placeholder: opts.placeholder ?? "",
              defaultValue: opts.defaultValue ?? "",
              confirmText: opts.confirmText ?? "确定",
              cancelText: "取消",
            },
          });
        }),

      confirm: (opts) =>
        new Promise<boolean>((resolve) => {
          dialogResolver = (v) => resolve(v === "ok");
          set({
            dialog: {
              open: true,
              type: "confirm",
              title: opts.title,
              confirmText: opts.confirmText ?? "确定",
              cancelText: opts.cancelText ?? "取消",
            },
          });
        }),

      closeDialog: (value) => {
        set({
          dialog: {
            open: false,
            type: "prompt",
            title: "",
            confirmText: "确定",
            cancelText: "取消",
          },
        });
        if (dialogResolver) {
          dialogResolver(value);
          dialogResolver = null;
        }
      },

      startRecording: () => {
        const s = get();
        let subName = "";
        for (const p of s.projects) {
          const sub = p.subs.find((x) => x.id === s.selectedSubId);
          if (sub) { subName = `${p.name} · ${sub.name}`; break; }
        }
        const tagNames = s.tags
          .filter((t) => s.selectedTagIds.includes(t.id))
          .map((t) => t.name);
        set({ sheet: null });
        s.showToast(subName ? `已开始计时 · ${subName}（${tagNames.join("/")}）` : "已开始计时");
      },

      setAIMode: (mode) => set((s) => ({ ai: { ...s.ai, mode } })),
      setAIProvider: (provider) => set((s) => ({ ai: { ...s.ai, provider } })),
      setAIKey: (key) =>
        set((s) => ({
          ai: { ...s.ai, key, mode: key ? "own" : "demo" },
        })),

      uploadAIFile: (name) => {
        set({
          aiUploaded: true,
          aiAttachment: {
            name,
            sub: "✓ 已识别 · 资料分析→花生十三 · 判断推理→钩不了沉 · 言语→欣说 · 申论→站长",
          },
        });
        get().showToast("已选择文件 · 团团识别中…");
      },
      removeAIAttachment: () => set({ aiUploaded: false, aiAttachment: null }),

      toggleAIEntry: (id) =>
        set((s) => ({
          aiEntries: s.aiEntries.map((e) =>
            e.id === id ? { ...e, checked: !e.checked } : e
          ),
        })),

      addAIChat: (text) =>
        set((s) => ({
          aiMessages: [
            ...s.aiMessages,
            { id: uid("cm"), role: "me", text },
          ],
        })),

      addAIReply: (text) =>
        set((s) => ({
          aiMessages: [
            ...s.aiMessages,
            { id: uid("cm"), role: "ai", text },
          ],
        })),

      showAIResult: (text) => set({ aiResult: text, aiThinking: false }),
      closeAIResult: () => set({ aiResult: null }),

      openReview: (id) => set({ reviewOpen: id }),
      closeReview: () => set({ reviewOpen: null }),
      saveReview: (id, text) =>
        set((s) => ({
          blocks: s.blocks.map((b) =>
            b.id === id ? { ...b, review: text } : b
          ),
          reviewOpen: null,
        })),

      openMeSheet: (name) => set({ meSheet: name }),
      closeMeSheet: () => set({ meSheet: null }),

      addReference: (r) =>
        set((s) => ({
          reference: [...s.reference, { ...r, id: uid("ref") }],
        })),
      removeReference: (id) =>
        set((s) => ({
          reference: s.reference.filter((r) => r.id !== id),
        })),

      addResource: (r) =>
        set((s) => ({
          resources: [...s.resources, { ...r, id: uid("res") }],
        })),

      addAIPlan: () => {
        set((s) => {
          const checked = s.aiEntries.filter((e) => e.checked);
          if (checked.length === 0) return { sheet: null };
          const additions: DayPlanItem[] = checked.map((e) => ({
            id: uid("dp"),
            time: e.time,
            name: e.label.split(" · ")[0] || e.label,
            importance: "norm" as const,
            done: false,
          }));
          return {
            sheet: null,
            dayPlan: [...additions, ...s.dayPlan],
          };
        });
        get().showToast("已添加勾选的计划到今日时间轴");
      },

      focusStart: (taskName, minutes) => {
        const now = Date.now();
        const dur = minutes * 60000;
        set({
          focus: {
            taskId: uid("f"),
            taskName,
            startedAt: now,
            durationMs: dur,
            remainingMs: dur,
            running: true,
          },
        });
        get().showToast(`专注开始 · ${taskName}`);
      },
      focusPause: () =>
        set((s) => {
          if (!s.focus.running) return {};
          const remaining = s.focus.startedAt
            ? Math.max(0, s.focus.startedAt + s.focus.durationMs - Date.now())
            : s.focus.remainingMs;
          return { focus: { ...s.focus, running: false, remainingMs: remaining, startedAt: null } };
        }),
      focusResume: () =>
        set((s) => {
          if (s.focus.running || s.focus.remainingMs <= 0) return {};
          return {
            focus: {
              ...s.focus,
              running: true,
              startedAt: Date.now() - (s.focus.durationMs - s.focus.remainingMs),
            },
          };
        }),
      focusEnd: () =>
        set({
          focus: { taskId: null, taskName: "", startedAt: null, durationMs: 0, remainingMs: 0, running: false },
        }),
      focusTick: () =>
        set((s) => {
          if (!s.focus.running || !s.focus.startedAt) return {};
          const remaining = Math.max(0, s.focus.startedAt + s.focus.durationMs - Date.now());
          if (remaining <= 0) {
            return { focus: { ...s.focus, remainingMs: 0, running: false } };
          }
          return { focus: { ...s.focus, remainingMs: remaining } };
        }),
      recoverFocus: () =>
        set((s) => {
          if (s.focus.running && s.focus.startedAt) {
            const remaining = Math.max(0, s.focus.startedAt + s.focus.durationMs - Date.now());
            if (remaining <= 0) {
              return { focus: { ...s.focus, remainingMs: 0, running: false } };
            }
            return { focus: { ...s.focus, remainingMs: remaining } };
          }
          return {};
        }),

      setSettings: (patch) => set((s) => ({ settings: { ...s.settings, ...patch } })),

      exportData: () => {
        const s = get();
        const data: AppData = {} as AppData;
        for (const k of DATA_KEYS) (data as any)[k] = (s as any)[k];
        return JSON.stringify({ version: 1, exportedAt: new Date().toISOString(), data }, null, 2);
      },

      importData: (json) => {
        try {
          const parsed = JSON.parse(json);
          const data: AppData = parsed?.data ?? parsed;
          if (!data || !Array.isArray(data.reference) || !Array.isArray(data.memos)) {
            return { ok: false, error: "数据结构不完整，无法导入" };
          }
          const next: Partial<StoreState> = {};
          for (const k of DATA_KEYS) {
            if ((data as any)[k] !== undefined) (next as any)[k] = (data as any)[k];
          }
          set(next as StoreState);
          return { ok: true };
        } catch (e) {
          return { ok: false, error: "JSON 解析失败" };
        }
      },

      resetData: () => {
        const seed = seedData();
        const next: Partial<StoreState> = {};
        for (const k of DATA_KEYS) (next as any)[k] = (seed as any)[k];
        set({ ...(next as StoreState), sheet: null });
        get().showToast("已重置为初始示例数据");
      },
    }),
    {
      name: "timemaker-v1",
      version: 1,
      skipHydration: true,
      storage: createJSONStorage(() =>
        typeof window !== "undefined" ? window.localStorage : (undefined as any)
      ),
      partialize: (s) => {
        const out: Partial<AppData> = {};
        for (const k of DATA_KEYS) (out as any)[k] = (s as any)[k];
        return out as any;
      },
    }
  )
);

// 是否已完成客户端水合（用于避免 SSR/CSR 不一致）
let _hydrated = false;
export function useHydrated(): boolean {
  return _hydrated;
}
export function markHydrated() {
  _hydrated = true;
}
