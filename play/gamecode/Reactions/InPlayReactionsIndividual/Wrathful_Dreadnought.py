async def wrathful_dreadnought(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if player_owning_card.get_card_type_given_pos(planet_pos, unit_pos) == "Army":
            can_continue = True
            if can_continue:
                player_owning_card.get_card_given_pos(planet_pos, unit_pos).health_set_eop = 4
                self.delete_reaction()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target", current_reaction + " can only target army units.")
