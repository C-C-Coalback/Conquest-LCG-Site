async def dynastic_weaponry(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if "Dynastic Weaponry" not in primary_player.discard:
            self.delete_reaction()
        elif player_owning_card.get_card_given_pos(planet_pos, unit_pos).valid_target_dynastic_weaponry:
            card = self.preloaded_find_card("Dynastic Weaponry")
            if player_owning_card.attach_card(card, planet_pos, unit_pos):
                primary_player.discard.remove("Dynastic Weaponry")
                if "Dynastic Weaponry" in primary_player.discard:
                    self.create_reaction("Dynastic Weaponry", primary_player.name_player,
                                         (int(primary_player.get_number()), planet_pos, unit_pos))
                self.delete_reaction()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target", "Invalid target for Dynastic Weaponry.")
