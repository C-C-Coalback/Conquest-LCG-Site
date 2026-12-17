async def deathskull_lootas(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction):
    if game_update_string[1] == secondary_player.get_number():
        if secondary_player.get_card_type_given_pos(-2, unit_pos) == "Support":
            secondary_player.destroy_card_in_hq(unit_pos)
            self.mask_jain_zar_check_reactions(primary_player, secondary_player)
            self.delete_reaction()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              current_reaction + " can only target supports.")
