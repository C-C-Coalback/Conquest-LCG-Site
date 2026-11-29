async def murder_cogitator(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction):
    if primary_player.get_ability_given_pos(-2, unit_pos) == "Murder Cogitator":
        if primary_player.headquarters[unit_pos].get_ready():
            primary_player.exhaust_given_pos(-2, unit_pos)
            await primary_player.reveal_top_card_deck()
            card = primary_player.get_top_card_deck()
            if card is not None:
                if card.get_is_unit() and card.get_faction() == "Chaos":
                    await self.send_update_message("Card is drawn")
                    primary_player.draw_card()
                else:
                    await self.send_update_message("Card is not drawn")
            more = primary_player.search_card_in_hq("Murder Cogitator", ready_relevant=True)
            if not more:
                self.delete_reaction()
