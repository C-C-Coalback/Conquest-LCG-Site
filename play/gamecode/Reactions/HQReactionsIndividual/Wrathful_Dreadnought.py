async def wrathful_dreadnought(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction):
    if player_owning_card.check_is_unit_at_pos(-2, unit_pos):
        if player_owning_card.get_card_type_given_pos(-2, unit_pos) == "Army":
            player_owning_card.headquarters[unit_pos].health_set_eop = 4
            self.mask_jain_zar_check_reactions(primary_player, secondary_player)
            self.delete_reaction()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              current_reaction + " can only target army units.")
