from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud.charity_project import charity_project_crud
from app.crud.donation import donation_crud


async def invest_funds(session: AsyncSession):
    """Распределить средства между проектами."""
    open_projects = await charity_project_crud.get_multi_not_fully_invested(session)
    open_donations = await donation_crud.get_multi_not_fully_invested(session)

    for donation in open_donations:
        if donation.fully_invested:
            continue
  
        remaining_donation = donation.full_amount - donation.invested_amount

        for project in open_projects:
            if project.fully_invested:
                continue
            needed_amount = project.full_amount - project.invested_amount
            if remaining_donation <= 0:
                break

            investment_amount = min(remaining_donation, needed_amount)

            project.invested_amount += investment_amount
            donation.invested_amount += investment_amount
            remaining_donation -= investment_amount

            if project.invested_amount >= project.full_amount:
                project.fully_invested = True
                project.close_date = datetime.utcnow()

            if donation.invested_amount >= donation.full_amount:
                donation.fully_invested = True
                donation.close_date = datetime.utcnow()
                break

    await session.commit()


async def execute_investment_process(session: AsyncSession):
    """Процесс автоматического инвестирования."""

    open_projects = await charity_project_crud.get_multi_not_fully_invested(session)
    open_donations = await donation_crud.get_multi_not_fully_invested(session)

    for donation in open_donations:
        remaining_donation = donation.full_amount - donation.invested_amount

        for project in open_projects:
            if remaining_donation <= 0:
                break
            if project.fully_invested:
                continue
  
            needed_amount = project.full_amount - project.invested_amount

            if needed_amount > 0:
                investment_amount = min(remaining_donation, needed_amount)

                project.invested_amount += investment_amount
                if project.invested_amount >= project.full_amount:
                    project.fully_invested = True
                    project.close_date = datetime.utcnow()

                donation.invested_amount += investment_amount
                if donation.invested_amount >= donation.full_amount:
                    donation.fully_invested = True
                    donation.close_date = datetime.utcnow()
                remaining_donation -= investment_amount
                session.add(project)
                session.add(donation)

    await session.commit()