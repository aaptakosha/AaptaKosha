import { redirect } from "next/navigation";
import { content } from "@/lib/content";

export const dynamicParams = false;

export async function generateStaticParams() {
  const curricula = await content.getMany("curriculum");
  return curricula.map((c) => ({ year: String(c.year) }));
}

type Params = { params: Promise<{ year: string }> };

// /curriculum/1 has no page of its own: send it to that year's section of the curriculum list.
export default async function CurriculumYearPage({ params }: Params) {
  const { year } = await params;
  redirect(`/curriculum#year-${year}`);
}
