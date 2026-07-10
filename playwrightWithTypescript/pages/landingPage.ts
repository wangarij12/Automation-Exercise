import type { Page, Locator } from '@playwright/test';

export class LandingPage {
    readonly page: Page;
    readonly signupLoginLink: Locator;

    constructor(page: Page) {
        this.page = page;
        this.signupLoginLink = page.getByRole('link', { name: /signup \/ login/i });
    }

    async open() {
        await this.page.goto('/');
    }

    async goToSignup() {
        await this.signupLoginLink.click();
    }
}

